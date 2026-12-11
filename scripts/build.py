import argparse
import base64
import html
import re
import subprocess
from datetime import datetime
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
MD_PATH = ROOT_DIR / "guide.md"
IMG_DIR = ROOT_DIR / "images"
INDEX_OUT = ROOT_DIR / "index.html"
DIST_DIR = ROOT_DIR / "dist"
EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]


def resolve_img_src(src: str, embed_base64: bool) -> str:
    if not embed_base64:
        return src.replace("\\", "/")
    p = (ROOT_DIR / src).resolve()
    if not p.exists():
        p = IMG_DIR / Path(src).name
    data = p.read_bytes()
    return f"data:image/png;base64,{base64.b64encode(data).decode('ascii')}"


def inline_md(text: str) -> str:
    text = text.replace("<br/>", "___BR___").replace("<br>", "___BR___")
    text = html.escape(text)
    text = text.replace("___BR___", "<br>")
    text = re.sub(
        r'\[([^\]]+)\]\((https?://[^)]+)\)',
        r'<a href="\2" target="_blank" rel="noopener">\1</a>',
        text,
    )
    text = re.sub(r'`([^`]+)`', r'<span class="badge-order">\1</span>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)
    return text


def render_roadmap() -> str:
    steps = [
        ("Lv 1–5", "海滩起步", "暗影斗篷 + 虛空匕首<br>冰凍陷阱 / 毒蛇打擊"),
        ("Lv 6–14", "碎冰成型", "冰凍陷阱 冻结<br>震盪陷阱 碎冰爆发"),
        ("Lv 15–30", "16 级质变", "做 6 词 2 孔 甕陷阱<br>冰凍印記 + 冰霜之捷"),
        ("Lv 31–51", "闇影核爆", "感電陷阱 + 引爆<br>潜行 30 闇影 60% 增伤"),
        ("Lv 52+", "物理大转型", "群集陷阱 单体爆发<br>虛無陷阱 清图 + 絕望"),
    ]
    cards = []
    for idx, (lvl, title, desc) in enumerate(steps):
        cards.append(
            f'<div class="flow-card">'
            f'<div class="flow-lvl">{lvl}</div>'
            f'<div class="flow-title">{title}</div>'
            f'<div class="flow-desc">{desc}</div>'
            f'</div>'
        )
        if idx < len(steps) - 1:
            cards.append('<div class="flow-arrow">➜</div>')
    return '<div class="flow-wrap">' + "".join(cards) + "</div>"


def render_list(list_lines: list[str]) -> str:
    is_ordered = bool(re.match(r'^\d+\.\s+', list_lines[0].strip()))
    tag = "ol" if is_ordered else "ul"
    html_parts = [f"<{tag}>"]
    idx = 0
    while idx < len(list_lines):
        raw = list_lines[idx]
        indent = len(raw) - len(raw.lstrip(" "))
        content = re.sub(r'^(\s*[-*]|\s*\d+\.)\s+', '', raw)
        html_parts.append(f"<li>{inline_md(content)}")
        nested = []
        while idx + 1 < len(list_lines) and (
            len(list_lines[idx + 1]) - len(list_lines[idx + 1].lstrip(" "))
        ) > indent:
            idx += 1
            nested.append(list_lines[idx])
        if nested:
            html_parts.append(render_list(nested))
        html_parts.append("</li>")
        idx += 1
    html_parts.append(f"</{tag}>")
    return "".join(html_parts)


def render_block_lines(blines: list[str]) -> str:
    res = []
    buf_list = []
    for ln in blines:
        s = ln.strip()
        if not s:
            continue
        if re.match(r'^[-*]\s+', s):
            buf_list.append(ln)
        else:
            if buf_list:
                res.append(render_list(buf_list))
                buf_list = []
            res.append(f"<p>{inline_md(s)}</p>")
    if buf_list:
        res.append(render_list(buf_list))
    return "".join(res)


def parse_markdown(md_text: str, embed_base64: bool) -> str:
    lines = md_text.splitlines()
    out = []
    i = 0
    n = len(lines)
    section_idx = 0

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if i == 0 and stripped.startswith("# "):
            i += 1
            continue
        if not stripped:
            i += 1
            continue
        if stripped == "---":
            out.append("<hr>")
            i += 1
            continue

        if stripped.startswith("```mermaid"):
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                i += 1
            i += 1
            out.append(render_roadmap())
            continue

        if stripped.startswith("````carousel"):
            i += 1
            imgs = []
            while i < n and not lines[i].strip().startswith("````"):
                m = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)$', lines[i].strip())
                if m:
                    imgs.append((m.group(1), m.group(2)))
                i += 1
            i += 1
            out.append('<div class="img-grid">')
            for cap, src in imgs:
                img_src = resolve_img_src(src, embed_base64)
                out.append(
                    f'<figure class="shot-card">'
                    f'<img src="{img_src}" alt="{html.escape(cap)}" loading="lazy" onclick="openLightbox(this)">'
                    f'<figcaption>{html.escape(cap)}（点击图片可放大）</figcaption>'
                    f'</figure>'
                )
            out.append("</div>")
            continue

        if stripped.startswith("## "):
            section_idx += 1
            title = stripped[3:].strip()
            out.append(f'<h2 id="sec-{section_idx}">{inline_md(title)}</h2>')
            i += 1
            continue
        if stripped.startswith("### "):
            title = stripped[4:].strip()
            out.append(f'<h3 id="sub-{section_idx}-{i}">{inline_md(title)}</h3>')
            i += 1
            continue

        m_img = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)$', stripped)
        if m_img:
            cap, src = m_img.group(1), m_img.group(2)
            img_src = resolve_img_src(src, embed_base64)
            out.append(
                f'<figure class="shot-card shot-single">'
                f'<img src="{img_src}" alt="{html.escape(cap)}" loading="lazy" onclick="openLightbox(this)">'
                f'<figcaption>{html.escape(cap)}（点击图片可放大）</figcaption>'
                f'</figure>'
            )
            i += 1
            continue

        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(lines[i].strip()[1:].lstrip())
                i += 1
            first = bq_lines[0] if bq_lines else ""
            m_alert = re.match(r'^\[!(IMPORTANT|TIP|NOTE|WARNING|CAUTION)\]$', first)
            if m_alert:
                kind = m_alert.group(1).lower()
                label_map = {
                    "important": "📌 版本与进度说明",
                    "tip": "💡 实战核心提示",
                    "note": "📝 避坑与占位说明",
                    "warning": "⚠️ 当前未完待续提醒",
                    "caution": "🚨 重要警告",
                }
                body_html = render_block_lines(bq_lines[1:])
                out.append(
                    f'<div class="callout callout-{kind}">'
                    f'<div class="callout-title">{label_map[kind]}</div>'
                    f'<div class="callout-body">{body_html}</div>'
                    f'</div>'
                )
            else:
                body_html = render_block_lines(bq_lines)
                out.append(f'<blockquote class="combo-box">{body_html}</blockquote>')
            continue

        if stripped.startswith("|") and i + 1 < n and re.match(r'^\|[\s:|-]+\|$', lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cols = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cols)
                i += 1
            tbl = ['<div class="table-wrap"><table><thead><tr>']
            for h in headers:
                tbl.append(f"<th>{inline_md(h)}</th>")
            tbl.append("</tr></thead><tbody>")
            for r in rows:
                tbl.append("<tr>")
                for idx_c, c in enumerate(r):
                    cls = ' class="col-first"' if idx_c == 0 else ""
                    tbl.append(f"<td{cls}>{inline_md(c)}</td>")
                tbl.append("</tr>")
            tbl.append("</tbody></table></div>")
            out.append("".join(tbl))
            continue

        if re.match(r'^[-*]\s+', stripped) or re.match(r'^\d+\.\s+', stripped):
            list_lines = []
            while i < n and (
                re.match(r'^\s*[-*]\s+', lines[i])
                or re.match(r'^\s*\d+\.\s+', lines[i])
            ):
                list_lines.append(lines[i])
                i += 1
            out.append(render_list(list_lines))
            continue

        para = []
        while i < n and lines[i].strip() and not (
            lines[i].strip().startswith(("#", ">", "|", "---", "```", "!["))
            or re.match(r'^[-*]\s+', lines[i].strip())
            or re.match(r'^\d+\.\s+', lines[i].strip())
        ):
            para.append(lines[i].strip())
            i += 1
        out.append(f'<p>{inline_md(" ".join(para))}</p>')

    return "\n".join(out)


def build_html(body_html: str, default_theme: str = "dark") -> str:
    updated_at = datetime.now().strftime("%Y-%m-%d")
    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="{default_theme}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Fubgun《流放之路 2》1.0 暗影开荒完整攻略</title>
<style>
  :root {{
    --bg: #111318;
    --surface: #181c24;
    --surface-2: #202633;
    --border: #2c3445;
    --text: #e6e9ef;
    --muted: #9aa4b8;
    --accent: #e0b36a;
    --accent-2: #7cc4fa;
    --strong: #f6d594;
    --table-head: #222938;
    --table-stripe: rgba(255,255,255,0.025);
    --callout-imp-bg: rgba(224, 179, 106, 0.10);
    --callout-imp-bd: #e0b36a;
    --callout-tip-bg: rgba(74, 222, 128, 0.09);
    --callout-tip-bd: #4ade80;
    --callout-note-bg: rgba(96, 165, 250, 0.10);
    --callout-note-bd: #60a5fa;
    --callout-warn-bg: rgba(251, 146, 60, 0.11);
    --callout-warn-bd: #fb923c;
  }}

  [data-theme="light"] {{
    --bg: #f6f7f9;
    --surface: #ffffff;
    --surface-2: #f1f3f7;
    --border: #dde2ec;
    --text: #1f2430;
    --muted: #5a6478;
    --accent: #9a5b13;
    --accent-2: #1d5fa8;
    --strong: #873e09;
    --table-head: #eef1f6;
    --table-stripe: #fafbfd;
    --callout-imp-bg: #fff8eb;
    --callout-imp-bd: #c9821e;
    --callout-tip-bg: #eefbf2;
    --callout-tip-bd: #1f8a4c;
    --callout-note-bg: #eff6ff;
    --callout-note-bd: #2563eb;
    --callout-warn-bg: #fff4ed;
    --callout-warn-bd: #d95d16;
  }}

  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: "Microsoft YaHei", "PingFang SC", "Noto Sans SC", system-ui, -apple-system, sans-serif;
    line-height: 1.7;
    font-size: 15px;
    -webkit-font-smoothing: antialiased;
  }}

  .topbar {{
    position: sticky;
    top: 0;
    z-index: 50;
    background: color-mix(in srgb, var(--surface) 92%, transparent);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid var(--border);
    padding: 10px 16px;
  }}
  .topbar-inner {{
    max-width: 1020px;
    margin: 0 auto;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
  }}
  .nav-links {{
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
  }}
  .nav-links a {{
    text-decoration: none;
    color: var(--muted);
    font-size: 13px;
    padding: 4px 10px;
    border-radius: 6px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    transition: all 0.15s;
  }}
  .nav-links a:hover {{
    color: var(--accent);
    border-color: var(--accent);
  }}
  .theme-btn {{
    cursor: pointer;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    padding: 5px 12px;
    border-radius: 6px;
    font-size: 13px;
    font-weight: 600;
  }}
  .theme-btn:hover {{ border-color: var(--accent); color: var(--accent); }}

  .container {{
    max-width: 1020px;
    margin: 22px auto 60px;
    padding: 0 18px;
  }}

  .hero {{
    background: linear-gradient(135deg, var(--surface) 0%, var(--surface-2) 100%);
    border: 1px solid var(--border);
    border-top: 4px solid var(--accent);
    border-radius: 14px;
    padding: 26px 28px;
    margin-bottom: 24px;
  }}
  .hero-tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 12px;
  }}
  .tag {{
    font-size: 12px;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 999px;
    background: var(--callout-imp-bg);
    color: var(--accent);
    border: 1px solid color-mix(in srgb, var(--accent) 40%, transparent);
  }}
  .hero h1 {{
    margin: 0 0 8px;
    font-size: 26px;
    line-height: 1.3;
    color: var(--text);
  }}
  .hero-sub {{
    margin: 0;
    color: var(--muted);
    font-size: 14px;
  }}

  .content {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 28px 30px;
  }}

  h2 {{
    margin: 34px 0 14px;
    padding-bottom: 8px;
    border-bottom: 2px solid var(--border);
    font-size: 21px;
    color: var(--accent);
    scroll-margin-top: 72px;
  }}
  h2:first-child {{ margin-top: 6px; }}
  h3 {{
    margin: 26px 0 10px;
    font-size: 17px;
    color: var(--accent-2);
    scroll-margin-top: 72px;
  }}
  p {{ margin: 10px 0; }}
  ul, ol {{ margin: 8px 0 14px; padding-left: 22px; }}
  li {{ margin: 5px 0; }}
  hr {{ border: none; border-top: 1px dashed var(--border); margin: 26px 0; }}
  strong {{ color: var(--strong); font-weight: 700; }}
  a {{ color: var(--accent-2); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}

  .badge-order {{
    display: inline-block;
    font-size: 12px;
    font-weight: 700;
    padding: 0 5px;
    border-radius: 4px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    color: var(--accent);
    vertical-align: baseline;
  }}

  .flow-wrap {{
    display: flex;
    align-items: stretch;
    gap: 8px;
    margin: 18px 0 22px;
    overflow-x: auto;
    padding: 4px 2px;
  }}
  .flow-card {{
    flex: 1 1 0;
    min-width: 145px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-top: 3px solid var(--accent);
    border-radius: 10px;
    padding: 12px 11px;
  }}
  .flow-lvl {{
    font-size: 12px;
    font-weight: 700;
    color: var(--accent);
    margin-bottom: 2px;
  }}
  .flow-title {{
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 6px;
    color: var(--text);
  }}
  .flow-desc {{
    font-size: 12.5px;
    color: var(--muted);
    line-height: 1.5;
  }}
  .flow-arrow {{
    display: flex;
    align-items: center;
    color: var(--accent);
    font-weight: 700;
    font-size: 16px;
    flex-shrink: 0;
  }}

  .callout {{
    border-left: 4px solid;
    border-radius: 0 10px 10px 0;
    padding: 13px 16px;
    margin: 16px 0;
    break-inside: avoid;
  }}
  .callout-important {{ background: var(--callout-imp-bg); border-color: var(--callout-imp-bd); }}
  .callout-tip {{ background: var(--callout-tip-bg); border-color: var(--callout-tip-bd); }}
  .callout-note {{ background: var(--callout-note-bg); border-color: var(--callout-note-bd); }}
  .callout-warning {{ background: var(--callout-warn-bg); border-color: var(--callout-warn-bd); }}
  .callout-title {{
    font-weight: 700;
    font-size: 14px;
    margin-bottom: 6px;
  }}
  .callout-body p:last-child, .callout-body ul:last-child {{ margin-bottom: 0; }}

  .combo-box {{
    margin: 12px 0 16px;
    padding: 12px 16px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent-2);
    border-radius: 8px;
    break-inside: avoid;
  }}
  .combo-box p {{ margin: 4px 0; }}

  .table-wrap {{
    overflow-x: auto;
    margin: 14px 0 18px;
    border: 1px solid var(--border);
    border-radius: 10px;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 13.8px;
  }}
  thead {{ background: var(--table-head); }}
  th, td {{
    padding: 9px 12px;
    text-align: left;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }}
  th {{
    font-weight: 700;
    color: var(--text);
    white-space: nowrap;
  }}
  tbody tr:nth-child(even) {{ background: var(--table-stripe); }}
  tbody tr:last-child td {{ border-bottom: none; }}
  td.col-first {{ white-space: nowrap; }}

  .shot-card {{
    margin: 16px 0 20px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px;
    text-align: center;
    break-inside: avoid;
  }}
  .shot-card img {{
    max-width: 100%;
    height: auto;
    border-radius: 6px;
    cursor: zoom-in;
    display: block;
    margin: 0 auto;
  }}
  .shot-card figcaption {{
    margin-top: 8px;
    font-size: 12.5px;
    color: var(--muted);
  }}
  .img-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
    margin: 14px 0 18px;
  }}
  .img-grid .shot-card {{ margin: 0; }}

  .footer {{
    text-align: center;
    color: var(--muted);
    font-size: 12.5px;
    margin-top: 26px;
  }}

  .lightbox {{
    display: none;
    position: fixed;
    inset: 0;
    z-index: 999;
    background: rgba(0,0,0,0.88);
    align-items: center;
    justify-content: center;
    padding: 20px;
    cursor: zoom-out;
  }}
  .lightbox.open {{ display: flex; }}
  .lightbox img {{
    max-width: 96vw;
    max-height: 92vh;
    border-radius: 8px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.6);
  }}

  @media (max-width: 720px) {{
    .content {{ padding: 18px 14px; }}
    .hero {{ padding: 18px 16px; }}
    .hero h1 {{ font-size: 20px; }}
    .img-grid {{ grid-template-columns: 1fr; }}
    td.col-first {{ white-space: normal; }}
  }}

  @page {{
    size: A4;
    margin: 11mm 10mm 12mm 10mm;
  }}
  @media print {{
    body {{
      background: #ffffff !important;
      color: #1f2430 !important;
      font-size: 11.5px;
      line-height: 1.5;
    }}
    .topbar, .lightbox, .footer {{ display: none !important; }}
    .container {{ max-width: 100%; margin: 0; padding: 0; }}
    .hero {{
      padding: 14px 16px;
      margin-bottom: 12px;
      border-radius: 8px;
      background: #fafbfc !important;
      border: 1px solid #d5dbe6 !important;
      border-top: 3px solid #9a5b13 !important;
    }}
    .hero h1 {{ font-size: 18px; }}
    .content {{ padding: 0; border: none; background: #ffffff !important; }}
    h2 {{ font-size: 15px; margin: 18px 0 8px; padding-bottom: 4px; break-after: avoid; }}
    h3 {{ font-size: 13px; margin: 14px 0 6px; break-after: avoid; }}
    .flow-wrap {{ overflow: visible; gap: 5px; margin: 10px 0 12px; break-inside: avoid; }}
    .flow-card {{ min-width: 0; padding: 7px 7px; background: #f6f8fb !important; }}
    .flow-title {{ font-size: 11.5px; }}
    .flow-desc {{ font-size: 10px; }}
    .table-wrap {{ overflow: visible; margin: 8px 0 12px; border-radius: 6px; }}
    table {{ font-size: 10.5px; }}
    th, td {{ padding: 5px 7px; }}
    tr {{ break-inside: avoid; }}
    td.col-first {{ white-space: normal; width: 22%; }}
    .shot-card {{ margin: 8px 0 12px; padding: 6px; background: #f8f9fb !important; break-inside: avoid; }}
    .shot-card img {{ max-height: 118mm; width: auto; max-width: 100%; }}
    .shot-card figcaption {{ font-size: 9.5px; margin-top: 4px; }}
    .callout, .combo-box {{ padding: 8px 11px; margin: 8px 0 10px; font-size: 11px; }}
    hr {{ margin: 12px 0; }}
  }}
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-inner">
      <div class="nav-links">
        <a href="#sec-1">一、思路</a>
        <a href="#sec-2">二、装备通货</a>
        <a href="#sec-3">三、分阶段连法</a>
        <a href="#sec-4">四、天赋昇華</a>
        <a href="#sec-5">五、永久奖励</a>
        <a href="#sec-6">六、术语速查</a>
      </div>
      <button class="theme-btn" onclick="toggleTheme()" id="themeBtn">☀️ 切换浅色</button>
    </div>
  </div>

  <div class="container">
    <header class="hero">
      <div class="hero-tags">
        <span class="tag">Path of Exile 2 · 1.0</span>
        <span class="tag">暗影刺客 · 潛伏者</span>
        <span class="tag">Fubgun 开荒攻略</span>
        <span class="tag">简中正文 · 繁中游戏术语</span>
      </div>
      <h1>Fubgun《流放之路 2》1.0 暗影开荒完整攻略</h1>
      <p class="hero-sub">涵盖 Lv 1–52+ 全阶段技能连法、Boss 爆发循环、16 级做装节奏、原站高清面板截图与全章节永久奖励速查</p>
    </header>

    <main class="content">
      {body_html}
    </main>

    <footer class="footer">
      最近构建同步：{updated_at} · 攻略原作：<a href="https://mobalytics.gg/poe-2/builds/shadow-league-starter-leveling-guide" target="_blank" rel="noopener">Fubgun on Mobalytics</a> · 繁中译名参考：<a href="https://poe2db.tw/tw" target="_blank" rel="noopener">PoE2DB</a>
    </footer>
  </div>

  <div class="lightbox" id="lightbox" onclick="this.classList.remove('open')">
    <img id="lightboxImg" src="" alt="放大预览">
  </div>

<script>
  function openLightbox(img) {{
    document.getElementById('lightboxImg').src = img.src;
    document.getElementById('lightbox').classList.add('open');
  }}
  document.addEventListener('keydown', (e) => {{
    if (e.key === 'Escape') document.getElementById('lightbox').classList.remove('open');
  }});
  function toggleTheme() {{
    const root = document.documentElement;
    const btn = document.getElementById('themeBtn');
    if (root.getAttribute('data-theme') === 'dark') {{
      root.setAttribute('data-theme', 'light');
      btn.textContent = '🌙 切换深色';
    }} else {{
      root.setAttribute('data-theme', 'dark');
      btn.textContent = '☀️ 切换浅色';
    }}
  }}
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Build PoE 2 Fubgun Shadow guide site and optional exports.")
    parser.add_argument("--export", action="store_true", help="Also export standalone HTML and PDF into dist/")
    args = parser.parse_args()

    md_text = MD_PATH.read_text(encoding="utf-8")

    # 1. Fast online site index.html (relative image paths)
    web_body = parse_markdown(md_text, embed_base64=False)
    INDEX_OUT.write_text(build_html(web_body, default_theme="dark"), encoding="utf-8")
    print(f"Built online page: {INDEX_OUT} ({INDEX_OUT.stat().st_size / 1024:.1f} KB)")

    if args.export:
        DIST_DIR.mkdir(parents=True, exist_ok=True)
        standalone_body = parse_markdown(md_text, embed_base64=True)
        standalone_html = DIST_DIR / "Fubgun_PoE2_1.0_暗影开荒攻略.html"
        standalone_html.write_text(build_html(standalone_body, default_theme="dark"), encoding="utf-8")
        print(f"Exported standalone HTML: {standalone_html} ({standalone_html.stat().st_size / 1024:.1f} KB)")

        edge = next((p for p in EDGE_CANDIDATES if p.exists()), None)
        if edge:
            print_tmp = DIST_DIR / "_print_tmp.html"
            pdf_out = DIST_DIR / "Fubgun_PoE2_1.0_暗影开荒攻略.pdf"
            print_tmp.write_text(build_html(standalone_body, default_theme="light"), encoding="utf-8")
            try:
                res = subprocess.run(
                    [
                        str(edge),
                        "--headless=new",
                        "--disable-gpu",
                        "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf_out}",
                        print_tmp.as_uri(),
                    ],
                    capture_output=True,
                    text=True,
                )
                if res.returncode != 0:
                    raise RuntimeError(res.stderr)
                print(f"Exported PDF: {pdf_out} ({pdf_out.stat().st_size / 1024:.1f} KB)")
            finally:
                if print_tmp.exists():
                    print_tmp.unlink()
        else:
            print("Warning: Edge/Chrome not found; skipped PDF export.")


if __name__ == "__main__":
    main()
