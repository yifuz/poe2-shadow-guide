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
ICON_DIR = IMG_DIR / "icons"
INDEX_OUT = ROOT_DIR / "index.html"
DIST_DIR = ROOT_DIR / "dist"
EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]

# Mapping from exact Traditional Chinese in-game names to (icon_stem, kind)
# kind: "skill" | "support" | "passive"
ICON_SPECS: list[tuple[str, str, str]] = [
    # Active / Trap / Aura / Curse Skills
    ("彈片陷阱", "shrapnel_trap", "skill"),
    ("毒蛇打擊", "viper_strike", "skill"),
    ("冰凍陷阱", "freezing_trap", "skill"),
    ("虛空匕首", "ethereal_knives", "skill"),
    ("寒霜爆", "frost_bomb", "skill"),
    ("暗影斗篷", "shroud", "skill"),
    ("震盪陷阱", "concussive_trap", "skill"),
    ("閃電風暴", "thunderstorm", "skill"),
    ("冰霜之捷", "herald_of_ice", "skill"),
    ("冰凍印記", "freezing_mark", "skill"),
    ("感電陷阱", "electrocution_trap", "skill"),
    ("引爆", "detonate", "skill"),
    ("拾荒者護板", "scrap_collector", "skill"),
    ("群集陷阱", "cluster_trap", "skill"),
    ("虛無陷阱", "null_trap", "skill"),
    ("絕望", "despair", "skill"),
    ("脆弱", "vulnerability", "skill"),
    ("風魔舞者", "wind_dancer", "skill"),
    ("飛鏢陷阱", "dart_trap", "skill"),
    ("元素要害", "elemental_weakness", "skill"),
    ("火焰陷阱", "fire_trap", "skill"),
    # Support Gems (longer names with tier numerals first)
    ("野性殘暴 II", "brutality_2", "support"),
    ("野性殘暴 I", "brutality_1", "support"),
    ("野性殘暴", "brutality_1", "support"),
    ("霜咬 II", "ice_bite_2", "support"),
    ("霜咬 I", "ice_bite_1", "support"),
    ("霜咬", "ice_bite_1", "support"),
    ("集中範圍", "concentrated_area", "support"),
    ("元素武裝 II", "elemental_armament_2", "support"),
    ("元素武裝 I", "elemental_armament_1", "support"),
    ("元素武裝", "elemental_armament_1", "support"),
    ("元素專注", "elemental_focus", "support"),
    ("重新佈署 II", "rearm_2", "support"),
    ("重新佈署 I", "rearm_1", "support"),
    ("重新佈署", "rearm_1", "support"),
    ("範圍擴大 II", "magnified_area_2", "support"),
    ("範圍擴大 I", "magnified_area_1", "support"),
    ("範圍擴大", "magnified_area_1", "support"),
    ("審慎", "deliberation", "support"),
    ("強力曝曬", "potent_exposure", "support"),
    ("延長持續時間 I", "prolonged_duration_1", "support"),
    ("延長持續時間", "prolonged_duration_1", "support"),
    ("深度冰凍", "deep_freeze", "support"),
    ("永恆印記", "eternal_mark", "support"),
    ("神經超載", "neural_overload", "support"),
    ("亢奮", "innervate", "support"),
    ("隱匿", "conceal", "support"),
    ("疾速攻擊 III", "rapid_attacks", "support"),
    ("疾速攻擊 II", "rapid_attacks", "support"),
    ("疾速攻擊", "rapid_attacks", "support"),
    ("燐火", "wildfire", "support"),
    ("點燃 II", "ignite_2", "support"),
    ("連鎖 II", "chain_2", "support"),
    ("分裂", "fork", "support"),
    ("盛怒 III", "rage_3", "support"),
    ("和諧殘跡 II", "harmonic_remnants_2", "support"),
    ("和諧殘跡", "harmonic_remnants_2", "support"),
    ("混沌同調", "chaos_attunement", "support"),
    ("冰冷同調", "cold_attunement", "support"),
    ("強效詛咒", "heightened_curse", "support"),
    ("效率 II", "efficiency_2", "support"),
    ("效率 I", "efficiency_2", "support"),
    ("效率", "efficiency_2", "support"),
    ("擊退", "knockback", "support"),
    ("活躍閃電 II", "living_lightning_2", "support"),
    ("活躍閃電", "living_lightning_2", "support"),
    # Infiltrator Ascendancy Nodes
    ("專業規劃", "asc_expert_planning", "ascendancy"),
    ("目標：帝王試煉迷宮", "asc_labyrinth", "ascendancy"),
    ("目標：馬雷葛蘿的工作坊", "asc_maligaro", "ascendancy"),
    ("宏偉劫盜", "asc_grand_heist", "ascendancy"),
    # Passive Tree Notables
    ("靈巧雙手", "nimble_hands", "passive"),
    ("弱點", "weak_points", "passive"),
    ("連續攻擊", "concussive_attack", "passive"),
    ("審慎計畫", "nimble_hands", "passive"),
    ("眩旋橫掃", "pas_attack_aoe", "passive"),
    ("殺手本能", "concussive_attack", "passive"),
    ("工程謎團", "pas_speed_recovery", "passive"),
    ("催化觸發", "pas_speed_recovery", "passive"),
    ("專業工兵", "pas_speed_recovery", "passive"),
    ("狂亂延伸", "pas_attack_aoe", "passive"),
    ("組織切除", "weak_points", "passive"),
    ("破壞裝置", "pas_trap_damage", "passive"),
    ("巧妙構築", "pas_trap_damage", "passive"),
    ("凋落尖刺", "weak_points", "passive"),
    ("拷問者的快感", "weak_points", "passive"),
    ("活體解剖", "weak_points", "passive"),
    ("無盡苦痛", "weak_points", "passive"),
    ("恐懼癱瘓", "pas_speed_recovery_notable", "passive"),
    ("來自暗影", "pas_stealth", "passive"),
    ("影行", "pas_mine_mana", "passive"),
    ("十重打擊", "pas_attack_speed", "passive"),
    ("如履薄冰", "pas_cold_damage", "passive"),
    ("厚重冰霜", "pas_cold_damage", "passive"),
    ("剝離防禦", "pas_elem_damage", "passive"),
    ("過度曝曬", "pas_elem_damage", "passive"),
    ("致盲打擊", "concussive_attack", "passive"),
]


def build_icon_lookup() -> dict[str, tuple[str, str]]:
    lookup: dict[str, tuple[str, str]] = {}
    for name, stem, kind in ICON_SPECS:
        for ext in (".webp", ".png"):
            p = ICON_DIR / f"{stem}{ext}"
            if p.exists():
                lookup[name] = (f"images/icons/{p.name}", kind)
                break
    return lookup


ICON_LOOKUP = build_icon_lookup()
SORTED_ICON_NAMES = sorted(ICON_LOOKUP.keys(), key=len, reverse=True)


def resolve_img_src(src: str, embed_base64: bool) -> str:
    if not embed_base64:
        return src.replace("\\", "/")
    p = (ROOT_DIR / src).resolve()
    if not p.exists():
        p = IMG_DIR / Path(src).name
    data = p.read_bytes()
    mime = "image/webp" if p.suffix.lower() == ".webp" else "image/png"
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


def render_icon_chip(label: str, embed_base64: bool, prefix: str = "", size_cls: str = "") -> str:
    info = ICON_LOOKUP.get(label)
    if not info:
        return f"<strong>{html.escape(prefix + label)}</strong>"
    rel_src, kind = info
    img_src = resolve_img_src(rel_src, embed_base64)
    cls = f"game-icon icon-{kind}" + (f" {size_cls}" if size_cls else "")
    prefix_html = f'<span class="icon-prefix">{html.escape(prefix)}</span>' if prefix else ""
    return (
        f'<span class="game-chip chip-{kind}">'
        f"{prefix_html}"
        f'<img class="{cls}" src="{img_src}" alt="{html.escape(label)}" loading="lazy">'
        f'<strong>{html.escape(label)}</strong>'
        f"</span>"
    )


def decorate_bold_token(raw_inner: str, embed_base64: bool) -> str:
    # Exact match
    if raw_inner in ICON_LOOKUP:
        return render_icon_chip(raw_inner, embed_base64)
    # Match optional count prefix such as "4× 彈片陷阱", "2 个 冰凍陷阱", "1× 感電陷阱"
    m_pref = re.match(r'^(\d+\s*[×x个個]\s*)(.+)$', raw_inner)
    if m_pref and m_pref.group(2) in ICON_LOOKUP:
        return render_icon_chip(m_pref.group(2), embed_base64, prefix=m_pref.group(1))
    # Match combined phrase containing a known skill/support name only if it's e.g. "16 级做 6 词 2 孔 甕陷阱" (no icon)
    # Also handle "6 级前..." etc. — do NOT blindly inject into long headings
    return f"<strong>{html.escape(raw_inner)}</strong>"


def inline_md(text: str, embed_base64: bool = False) -> str:
    text = text.replace("<br/>", "___BR___").replace("<br>", "___BR___")

    # Protect bold spans so we can cleanly replace matching skills/supports/passives with icon chips
    bold_tokens: list[str] = []

    def _capture_bold(m: re.Match) -> str:
        idx = len(bold_tokens)
        bold_tokens.append(decorate_bold_token(m.group(1), embed_base64))
        return f"___BOLD_{idx}___"

    text = re.sub(r'\*\*([^*]+)\*\*', _capture_bold, text)
    text = html.escape(text)
    text = text.replace("___BR___", "<br>")

    # Links [text](url)
    text = re.sub(
        r'\[([^\]]+)\]\((https?://[^)]+)\)',
        r'<a href="\2" target="_blank" rel="noopener">\1</a>',
        text,
    )
    prefix = "../" if embed_base64 else ""
    text = re.sub(
        r'\[([^\]]+)\]\(([\w-]+\.html)\)',
        rf'<a href="{prefix}\2">\1</a>',
        text,
    )
    # Inline code `...`
    text = re.sub(r'`([^`]+)`', r'<span class="badge-order">\1</span>', text)
    # Italic *...*
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)

    # Restore bold / icon chips
    for idx, tok_html in enumerate(bold_tokens):
        text = text.replace(f"___BOLD_{idx}___", tok_html)
    return text


def render_roadmap(embed_base64: bool) -> str:
    steps = [
        ("Lv 1–5", "海滩起步", ["暗影斗篷", "虛空匕首", "冰凍陷阱", "毒蛇打擊"], "潜行起手 + 冰凍/穿刺过渡"),
        ("Lv 6–14", "碎冰成型", ["冰凍陷阱", "震盪陷阱"], "冻结目标 + 震盪碎冰高爆发"),
        ("Lv 15–30", "16 级质变", ["冰凍印記", "元素要害", "火焰陷阱"], "16 级做 6 词 2 孔甕陷阱"),
        ("Lv 31–51", "二升核爆", ["飛鏢陷阱", "引爆"], "潜行 30 闇影引爆 + 飛鏢自動引刺"),
        ("Lv 52+", "震盪陷阱流", ["震盪陷阱", "虛無陷阱", "引爆"], "冻住后引爆，通关并点出工作坊后转终局"),
    ]
    cards = []
    for idx, (lvl, title, skills, desc) in enumerate(steps):
        icons_html = "".join(
            f'<img class="flow-mini-icon" src="{resolve_img_src(ICON_LOOKUP[s][0], embed_base64)}" alt="{s}" title="{s}">'
            for s in skills
            if s in ICON_LOOKUP
        )
        cards.append(
            f'<div class="flow-card">'
            f'<div class="flow-lvl">{lvl}</div>'
            f'<div class="flow-title">{title}</div>'
            f'<div class="flow-icons">{icons_html}</div>'
            f'<div class="flow-desc">{desc}</div>'
            f'</div>'
        )
        if idx < len(steps) - 1:
            cards.append('<div class="flow-arrow">➜</div>')
    return '<div class="flow-wrap">' + "".join(cards) + "</div>"


def try_render_notable_cards(list_lines: list[str], embed_base64: bool) -> str | None:
    """Detect Notable Priority or Ascendancy ordered lists and render dedicated PoE ring cards."""
    if len(list_lines) < 3 or len(list_lines) > 4:
        return None
    parsed = []
    kind_seen = None
    for raw in list_lines:
        m = re.match(r'^\s*(\d+)\.\s+\*\*([^*]+)\*\*（([^）]+)）：(.+)$', raw.strip())
        if not m:
            return None
        num, tc_name, en_name, desc = m.groups()
        if tc_name not in ICON_LOOKUP:
            return None
        k = ICON_LOOKUP[tc_name][1]
        if k not in ("passive", "ascendancy"):
            return None
        if kind_seen is None:
            kind_seen = k
        elif kind_seen != k:
            return None
        parsed.append((num, tc_name, en_name, desc))

    grid_cls = "notable-grid asc-grid" if kind_seen == "ascendancy" else "notable-grid"
    card_cls = "notable-card asc-card" if kind_seen == "ascendancy" else "notable-card"
    cards = [f'<div class="{grid_cls}">']
    for num, tc_name, en_name, desc in parsed:
        img_src = resolve_img_src(ICON_LOOKUP[tc_name][0], embed_base64)
        stat_parts = [s.strip() for s in desc.split("；") if s.strip()]
        stats_html = "".join(
            f'<div class="notable-stat">{inline_md(part, embed_base64)}</div>'
            for part in stat_parts
        )
        cards.append(
            f'<div class="{card_cls}">'
            f'  <div class="notable-icon-ring">'
            f'    <span class="notable-rank">{num}</span>'
            f'    <img src="{img_src}" alt="{html.escape(tc_name)}" loading="lazy">'
            f'  </div>'
            f'  <div class="notable-info">'
            f'    <div class="notable-name">{html.escape(tc_name)} <span class="notable-en">{html.escape(en_name)}</span></div>'
            f'    <div class="notable-stats">{stats_html}</div>'
            f'  </div>'
            f'</div>'
        )
    cards.append("</div>")
    return "\n".join(cards)


def render_list(list_lines: list[str], embed_base64: bool) -> str:
    notable_html = try_render_notable_cards(list_lines, embed_base64)
    if notable_html is not None:
        return notable_html

    is_ordered = bool(re.match(r'^\d+\.\s+', list_lines[0].strip()))
    tag = "ol" if is_ordered else "ul"
    html_parts = [f"<{tag}>"]
    idx = 0
    while idx < len(list_lines):
        raw = list_lines[idx]
        indent = len(raw) - len(raw.lstrip(" "))
        content = re.sub(r'^(\s*[-*]|\s*\d+\.)\s+', '', raw)
        html_parts.append(f"<li>{inline_md(content, embed_base64)}")
        nested = []
        while idx + 1 < len(list_lines) and (
            len(list_lines[idx + 1]) - len(list_lines[idx + 1].lstrip(" "))
        ) > indent:
            idx += 1
            nested.append(list_lines[idx])
        if nested:
            html_parts.append(render_list(nested, embed_base64))
        html_parts.append("</li>")
        idx += 1
    html_parts.append(f"</{tag}>")
    return "".join(html_parts)


def render_block_lines(blines: list[str], embed_base64: bool) -> str:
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
                res.append(render_list(buf_list, embed_base64))
                buf_list = []
            res.append(f"<p>{inline_md(s, embed_base64)}</p>")
    if buf_list:
        res.append(render_list(buf_list, embed_base64))
    return "".join(res)


TOC_SHORT_MAP = {
    "一、开荒核心思路与快捷工具": "一、思路与工具",
    "1. 商店正则（Vendor Regex，一键复制）": "商店正则",
    "二、装备、武器、药剂与通货规划": "二、装备与通货",
    "1. 关键武器升级节点（最重要！）": "武器升级节点",
    "2. 各部位词缀优先级与参考底材": "词缀与底材",
    "3. 符文、抗性与拆解/卖店建议": "符文与拆解",
    "三、分阶段技能连法与实战手法（5 个阶段）": "三、分阶段技能",
    "阶段 1：1–5 级（海滩起步 → 第一章前期）": "1–5 级 · 起步",
    "阶段 2：6–14 级（解锁震盪陷阱，进入碎冰爆发期）": "6–14 级 · 震盪碎冰",
    "阶段 3：15–30 级（16 级换甕陷阱 + 补元素要害 / 冰凍印記 / 火焰陷阱）": "15–30 级 · 16级甕陷阱",
    "阶段 4：31–51 级（二升飛鏢陷阱联动 + 闇影引爆核爆）": "31–51 级 · 引爆联动",
    "阶段 5：52+ 级（震盪陷阱流）": "52+ · 震盪陷阱流",
    "四、潛伏者昇華顺序与全阶段天赋树": "四、昇華与天赋",
    "1. 潛伏者（Infiltrator）昇華点法顺序": "昇華点",
    "2. 属性点分配原则": "属性点",
    "3. 全阶段天赋树走线图与核心显著天赋": "天赋树走线",
    "五、全章节剧情永久奖励速查表（照单打勾不漏点）": "五、永久奖励",
    "1. 必选分支奖励（Choices）": "分支选择",
    "2. 额外武器组天赋点（+2 点 / 处）": "额外天赋点",
    "3. 永久抗性、精魂、血量与功能解锁": "抗性与精魂",
    "六、附录：游戏内繁中 / 英文术语速查表": "六、术语速查",
}


def clean_toc_label(title: str) -> str:
    raw = re.sub(r'\*\*([^*]+)\*\*', r'\1', title).strip()
    if raw in TOC_SHORT_MAP:
        return TOC_SHORT_MAP[raw]
    # Fallback for any future newly added sections: strip parentheticals & leading numbers
    t = re.sub(r'（[^）]*）|\([^)]*\)', '', raw)
    t = re.sub(r'^\d+\.\s*', '', t)
    return t.strip()


def parse_markdown(md_text: str, embed_base64: bool) -> tuple[str, list[tuple[int, str, str]]]:
    lines = md_text.splitlines()
    out = []
    toc_items: list[tuple[int, str, str]] = []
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
            out.append(render_roadmap(embed_base64))
            continue

        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            code_txt = "\n".join(code_lines)
            out.append(
                f'<div class="code-box">'
                f'  <div class="code-box-head">'
                f'    <span>{html.escape(lang.upper() if lang else "CODE")}</span>'
                f'    <button type="button" class="copy-btn" onclick="copyCode(this)">📋 一键复制</button>'
                f'  </div>'
                f'  <pre><code>{html.escape(code_txt)}</code></pre>'
                f'</div>'
            )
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
            sec_id = f"sec-{section_idx}"
            toc_items.append((2, sec_id, clean_toc_label(title)))
            out.append(f'<h2 id="{sec_id}">{inline_md(title, embed_base64)}</h2>')
            i += 1
            continue
        if stripped.startswith("### "):
            title = stripped[4:].strip()
            sub_id = f"sub-{section_idx}-{i}"
            toc_items.append((3, sub_id, clean_toc_label(title)))
            out.append(f'<h3 id="{sub_id}">{inline_md(title, embed_base64)}</h3>')
            i += 1
            continue
        if stripped.startswith("#### "):
            title = stripped[5:].strip()
            out.append(f'<h4 id="sub4-{section_idx}-{i}">{inline_md(title, embed_base64)}</h4>')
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
                body_html = render_block_lines(bq_lines[1:], embed_base64)
                out.append(
                    f'<div class="callout callout-{kind}">'
                    f'<div class="callout-title">{label_map[kind]}</div>'
                    f'<div class="callout-body">{body_html}</div>'
                    f'</div>'
                )
            else:
                body_html = render_block_lines(bq_lines, embed_base64)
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
                tbl.append(f"<th>{inline_md(h, embed_base64)}</th>")
            tbl.append("</tr></thead><tbody>")
            for r in rows:
                tbl.append("<tr>")
                for idx_c, c in enumerate(r):
                    cls = ' class="col-first"' if idx_c == 0 else ""
                    tbl.append(f"<td{cls}>{inline_md(c, embed_base64)}</td>")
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
            out.append(render_list(list_lines, embed_base64))
            continue

        para = []
        while i < n and lines[i].strip() and not (
            lines[i].strip().startswith(("#", ">", "|", "---", "```", "!["))
            or re.match(r'^[-*]\s+', lines[i].strip())
            or re.match(r'^\d+\.\s+', lines[i].strip())
        ):
            para.append(lines[i].strip())
            i += 1
        out.append(f'<p>{inline_md(" ".join(para), embed_base64)}</p>')

    return "\n".join(out), toc_items


def render_sidebar_toc(toc_items: list[tuple[int, str, str]]) -> str:
    parts = ['<ul class="toc-list">']
    for level, item_id, label in toc_items:
        cls = "toc-h2" if level == 2 else "toc-h3"
        parts.append(
            f'<li class="{cls}">'
            f'<a href="#{item_id}" data-toc-id="{item_id}" onclick="closeDrawer()">{html.escape(label)}</a>'
            f'</li>'
        )
    parts.append("</ul>")
    return "\n".join(parts)


def render_build_switch(offline: bool) -> str:
    guides = [
        ("index.html", "陷阱开荒", "Fubgun"),
        ("endgame.html", "终局陷阱", "Fubgun"),
        ("gas-arrow.html", "毒氣箭矢", "Fubgun"),
        ("dagger.html", "匕首开荒", "GuyThatDies"),
    ]
    prefix = "../" if offline else ""
    links = []
    for filename, label, author in guides:
        current = filename == INDEX_OUT.name
        href = "#top" if current and offline else f"{prefix}{filename}"
        current_attr = ' aria-current="page"' if current else ""
        links.append(f'<a href="{href}"{current_attr}>{label} <small>({author})</small></a>')
    return '<nav class="build-switch" aria-label="切换暗影构筑">' + "".join(links) + "</nav>"


def build_html(body_html: str, toc_items: list[tuple[int, str, str]], default_theme: str = "dark", offline: bool = False) -> str:
    updated_at = datetime.now().strftime("%Y-%m-%d")
    toc_html = render_sidebar_toc(toc_items)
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
    --chip-skill-bg: rgba(224, 179, 106, 0.10);
    --chip-skill-bd: rgba(224, 179, 106, 0.35);
    --chip-support-bg: rgba(124, 196, 250, 0.09);
    --chip-support-bd: rgba(124, 196, 250, 0.30);
    --chip-passive-bg: rgba(245, 194, 87, 0.13);
    --chip-passive-bd: rgba(245, 194, 87, 0.45);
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
    --chip-skill-bg: #fdf6ea;
    --chip-skill-bd: #e2c28b;
    --chip-support-bg: #eef5fc;
    --chip-support-bd: #b7d3ef;
    --chip-passive-bg: #fef7e0;
    --chip-passive-bd: #dfc06c;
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
    line-height: 1.72;
    font-size: 15px;
    -webkit-font-smoothing: antialiased;
  }}

  /* Layout: Fixed Left Vertical Sidebar + Main Content */
  .mobile-bar {{
    display: none;
    position: sticky;
    top: 0;
    z-index: 60;
    background: color-mix(in srgb, var(--surface) 94%, transparent);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid var(--border);
    padding: 10px 14px;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
  }}
  .mobile-title {{
    font-size: 14px;
    font-weight: 700;
    color: var(--accent);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .menu-btn, .theme-btn {{
    cursor: pointer;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    padding: 5px 11px;
    border-radius: 7px;
    font-size: 13px;
    font-weight: 600;
    transition: all 0.15s;
    flex-shrink: 0;
  }}
  .menu-btn:hover, .theme-btn:hover {{ border-color: var(--accent); color: var(--accent); }}

  .page-shell {{
    display: flex;
    align-items: flex-start;
    max-width: 1360px;
    margin: 0 auto;
    min-height: 100vh;
  }}

  .sidebar {{
    position: sticky;
    top: 0;
    height: 100vh;
    width: 272px;
    flex-shrink: 0;
    background: var(--surface);
    border-right: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    z-index: 70;
  }}
  .sidebar-head {{
    padding: 18px 16px 14px;
    border-bottom: 1px solid var(--border);
  }}
  .sidebar-brand {{
    font-size: 15px;
    font-weight: 800;
    color: var(--accent);
    letter-spacing: 0.2px;
    margin-bottom: 3px;
  }}
  .sidebar-sub {{
    font-size: 12px;
    color: var(--muted);
    margin-bottom: 11px;
  }}
  .sidebar-actions {{
    display: flex;
    gap: 8px;
  }}
  .sidebar-actions .theme-btn {{
    flex: 1;
    text-align: center;
  }}
  .toc-scroll {{
    flex: 1;
    overflow-y: auto;
    padding: 12px 10px 18px;
    scrollbar-width: thin;
    scrollbar-color: var(--border) transparent;
  }}
  .toc-scroll::-webkit-scrollbar {{ width: 5px; }}
  .toc-scroll::-webkit-scrollbar-thumb {{ background: var(--border); border-radius: 4px; }}
  .toc-list {{
    list-style: none;
    margin: 0;
    padding: 0;
  }}
  .toc-list li {{
    margin: 2px 0;
  }}
  .toc-list a {{
    display: block;
    text-decoration: none;
    border-radius: 7px;
    border-left: 3px solid transparent;
    transition: all 0.14s ease;
    line-height: 1.45;
  }}
  .toc-h2 {{
    margin-top: 10px !important;
  }}
  .toc-h2:first-child {{
    margin-top: 0 !important;
  }}
  .toc-h2 a {{
    font-size: 13.5px;
    font-weight: 700;
    color: var(--text);
    padding: 6px 10px;
  }}
  .toc-h3 a {{
    font-size: 12.5px;
    font-weight: 500;
    color: var(--muted);
    padding: 4px 10px 4px 22px;
  }}
  .toc-list a:hover {{
    background: var(--surface-2);
    color: var(--accent);
    text-decoration: none;
  }}
  .toc-list a.active {{
    background: var(--callout-imp-bg);
    color: var(--accent);
    border-left-color: var(--accent);
    font-weight: 700;
  }}
  .sidebar-foot {{
    padding: 10px 14px;
    border-top: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    color: var(--muted);
  }}
  .sidebar-foot a {{
    color: var(--muted);
    font-weight: 600;
  }}
  .sidebar-foot a:hover {{ color: var(--accent); }}

  .drawer-backdrop {{
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.55);
    z-index: 65;
  }}
  .drawer-backdrop.open {{ display: block; }}

  .container {{
    flex: 1;
    min-width: 0;
    max-width: 1020px;
    margin: 0 auto;
    padding: 24px 28px 64px;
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
    scroll-margin-top: 24px;
  }}
  h2:first-child {{ margin-top: 6px; }}
  h3 {{
    margin: 26px 0 10px;
    font-size: 17px;
    color: var(--accent-2);
    scroll-margin-top: 24px;
  }}
  h4 {{
    margin: 20px 0 8px;
    font-size: 15px;
    color: var(--accent);
  }}
  .code-box {{
    margin: 12px 0 18px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow: hidden;
    break-inside: avoid;
  }}
  .code-box-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 12px;
    background: var(--table-head);
    border-bottom: 1px solid var(--border);
    font-size: 12px;
    font-weight: 700;
    color: var(--muted);
  }}
  .copy-btn {{
    cursor: pointer;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text);
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 600;
  }}
  .copy-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
  .code-box pre {{
    margin: 0;
    padding: 12px 14px;
    overflow-x: auto;
    white-space: pre-wrap;
    word-break: break-all;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 12.8px;
    line-height: 1.55;
    color: var(--strong);
  }}
  .chip-ascendancy {{
    background: rgba(192, 132, 252, 0.12);
    border-color: rgba(192, 132, 252, 0.42);
  }}
  .icon-ascendancy {{
    width: 22px;
    height: 22px;
    border-radius: 50%;
    border: 1.5px solid #c084fc;
    padding: 1px;
  }}
  .asc-grid {{
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }}
  .asc-card {{
    border-top-color: #c084fc;
  }}
  .asc-card .notable-icon-ring {{
    border-color: #c084fc;
    box-shadow: 0 0 12px rgba(192, 132, 252, 0.30);
  }}
  .asc-card .notable-rank {{
    background: #c084fc;
    color: #111318;
  }}
  p {{ margin: 10px 0; }}
  ul, ol {{ margin: 8px 0 14px; padding-left: 22px; }}
  li {{ margin: 6px 0; }}
  hr {{ border: none; border-top: 1px dashed var(--border); margin: 26px 0; }}
  strong {{ color: var(--strong); font-weight: 700; }}
  a {{ color: var(--accent-2); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}

  /* Inline game skill / support / passive icon chips */
  .game-chip {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 1px 7px 1px 3px;
    margin: 1px 1px;
    border-radius: 6px;
    vertical-align: -4px;
    line-height: 1.45;
    border: 1px solid transparent;
    white-space: nowrap;
  }}
  .chip-skill {{
    background: var(--chip-skill-bg);
    border-color: var(--chip-skill-bd);
  }}
  .chip-support {{
    background: var(--chip-support-bg);
    border-color: var(--chip-support-bd);
  }}
  .chip-passive {{
    background: var(--chip-passive-bg);
    border-color: var(--chip-passive-bd);
  }}
  .chip-support strong {{
    color: var(--accent-2);
  }}
  .icon-prefix {{
    font-size: 12px;
    font-weight: 700;
    color: var(--muted);
    padding-left: 3px;
  }}
  .game-icon {{
    width: 22px;
    height: 22px;
    object-fit: contain;
    flex-shrink: 0;
    border-radius: 4px;
    background: #0d1017;
    padding: 1px;
  }}
  .icon-support {{
    width: 20px;
    height: 20px;
    border-radius: 4px;
  }}
  .icon-passive {{
    width: 22px;
    height: 22px;
    border-radius: 50%;
    border: 1.5px solid #d4a44c;
    padding: 1px;
  }}

  /* Dedicated Notable Passive Cards */
  .notable-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
    margin: 14px 0 20px;
  }}
  .notable-card {{
    display: flex;
    align-items: flex-start;
    gap: 12px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-top: 3px solid var(--accent);
    border-radius: 12px;
    padding: 14px;
    break-inside: avoid;
  }}
  .notable-icon-ring {{
    position: relative;
    width: 52px;
    height: 52px;
    border-radius: 50%;
    background: radial-gradient(circle, #242018 0%, #0d0f14 75%);
    border: 2.5px solid #d9a74a;
    box-shadow: 0 0 12px rgba(217, 167, 74, 0.28);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .notable-icon-ring img {{
    width: 38px;
    height: 38px;
    object-fit: contain;
    border-radius: 50%;
  }}
  .notable-rank {{
    position: absolute;
    top: -6px;
    left: -6px;
    width: 20px;
    height: 20px;
    border-radius: 50%;
    background: var(--accent);
    color: #111318;
    font-size: 11px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 1px 4px rgba(0,0,0,0.4);
  }}
  .notable-info {{
    min-width: 0;
    flex: 1;
  }}
  .notable-name {{
    font-size: 15px;
    font-weight: 700;
    color: var(--strong);
    margin-bottom: 5px;
    line-height: 1.3;
  }}
  .notable-en {{
    display: inline-block;
    font-size: 12px;
    font-weight: 500;
    color: var(--muted);
    margin-left: 4px;
  }}
  .notable-stats {{
    display: flex;
    flex-direction: column;
    gap: 4px;
  }}
  .notable-stat {{
    font-size: 12.5px;
    color: var(--text);
    line-height: 1.45;
  }}
  .notable-stat .badge-order {{
    font-weight: 500;
    color: var(--text);
    background: transparent;
    border: none;
    padding: 0;
  }}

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
    min-width: 152px;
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
    margin-bottom: 7px;
    color: var(--text);
  }}
  .flow-icons {{
    display: flex;
    gap: 5px;
    flex-wrap: wrap;
    margin-bottom: 7px;
  }}
  .flow-mini-icon {{
    width: 26px;
    height: 26px;
    object-fit: contain;
    border-radius: 5px;
    background: #0d1017;
    border: 1px solid var(--chip-skill-bd);
    padding: 2px;
  }}
  .flow-desc {{
    font-size: 12.5px;
    color: var(--muted);
    line-height: 1.48;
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
    line-height: 2.0;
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
    vertical-align: middle;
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

  @media (max-width: 1060px) {{
    .mobile-bar {{ display: flex; }}
    .page-shell {{ display: block; }}
    .sidebar {{
      position: fixed;
      left: 0;
      top: 0;
      bottom: 0;
      width: 280px;
      max-width: 84vw;
      transform: translateX(-105%);
      transition: transform 0.22s ease;
      box-shadow: 4px 0 24px rgba(0,0,0,0.45);
    }}
    .sidebar.open {{ transform: translateX(0); }}
    .container {{ padding: 18px 16px 56px; }}
    h2, h3 {{ scroll-margin-top: 64px; }}
  }}
  @media (max-width: 820px) {{
    .notable-grid {{ grid-template-columns: 1fr; }}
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
    .sidebar, .mobile-bar, .drawer-backdrop, .lightbox, .footer {{ display: none !important; }}
    .page-shell {{ display: block; max-width: 100%; }}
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
    .game-icon {{ width: 16px; height: 16px; }}
    .flow-wrap {{ overflow: visible; gap: 5px; margin: 10px 0 12px; break-inside: avoid; }}
    .flow-card {{ min-width: 0; padding: 7px 7px; background: #f6f8fb !important; }}
    .flow-mini-icon {{ width: 18px; height: 18px; }}
    .flow-title {{ font-size: 11.5px; }}
    .flow-desc {{ font-size: 10px; }}
    .notable-grid {{ grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }}
    .notable-card {{ padding: 8px; background: #f8f9fb !important; }}
    .notable-icon-ring {{ width: 38px; height: 38px; }}
    .notable-icon-ring img {{ width: 28px; height: 28px; }}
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

  .build-switch {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 6px;
    margin: 12px 0;
  }}
  .build-switch a {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 2px;
    padding: 6px 4px;
    border: 1px solid var(--border);
    border-radius: 12px;
    background: var(--surface);
    color: var(--text);
    text-align: center;
    text-decoration: none;
    font-size: 12px;
    line-height: 1.2;
  }}
  .build-switch small {{ font-size: 10px; opacity: .85; }}
  .build-switch a:hover,
  .build-switch a:focus-visible,
  .build-switch a[aria-current="page"] {{
    border-color: var(--accent);
    color: var(--accent);
  }}
  .build-switch a[aria-current="page"] {{ background: var(--surface-2); font-weight: 700; }}
  @media print {{ .build-switch {{ display: none !important; }} }}
</style>
</head>
<body id="top">
  <div class="mobile-bar">
    <button class="menu-btn" onclick="openDrawer()">☰ 目录</button>
    <div class="mobile-title">PoE 2 · Fubgun 暗影开荒攻略</div>
    <button class="theme-btn" onclick="toggleTheme()" data-theme-btn>☀️ 浅色</button>
  </div>

  <div class="drawer-backdrop" id="drawerBackdrop" onclick="closeDrawer()"></div>

  <div class="page-shell">
    <aside class="sidebar" id="sidebar">
      <div class="sidebar-head">
        <div class="sidebar-brand">PoE 2 · 1.0 暗影开荒</div>
        <div class="sidebar-sub">Fubgun 潛伏者陷阱流 · 章节目录</div>
        {render_build_switch(offline)}
        <div class="sidebar-actions">
          <button class="theme-btn" onclick="toggleTheme()" data-theme-btn>☀️ 切换浅色</button>
        </div>
      </div>
      <nav class="toc-scroll" aria-label="攻略目录">
        {toc_html}
      </nav>
      <div class="sidebar-foot">
        <span>同步：{updated_at}</span>
        <a href="#top" onclick="closeDrawer()">↑ 回到顶部</a>
      </div>
    </aside>

    <div class="container">
      <header class="hero">
        <div class="hero-tags">
          <span class="tag">Path of Exile 2 · 1.0</span>
          <span class="tag">暗影刺客 · 潛伏者</span>
          <span class="tag">Fubgun 开荒攻略</span>
          <span class="tag">简中正文 · 繁中游戏术语</span>
        </div>
        <h1>Fubgun《流放之路 2》1.0 暗影开荒完整攻略</h1>
        <p class="hero-sub">涵盖 Lv 1–52+ 全阶段技能连法（含官方技能/辅助/天赋图标）、Boss 爆发循环、16 级做装节奏、原站高清面板截图与全章节永久奖励速查</p>
      </header>

      <main class="content">
        {body_html}
      </main>

      <footer class="footer">
        最近构建同步：{updated_at} · 攻略原作：<a href="https://mobalytics.gg/poe-2/builds/shadow-league-starter-leveling-guide" target="_blank" rel="noopener">Fubgun on Mobalytics</a> · 繁中译名与图标参考：<a href="https://poe2db.tw/tw" target="_blank" rel="noopener">PoE2DB</a>
      </footer>
    </div>
  </div>

  <div class="lightbox" id="lightbox" onclick="this.classList.remove('open')">
    <img id="lightboxImg" src="" alt="放大预览">
  </div>

<script>
  function openLightbox(img) {{
    document.getElementById('lightboxImg').src = img.src;
    document.getElementById('lightbox').classList.add('open');
  }}
  function copyCode(btn) {{
    const code = btn.closest('.code-box').querySelector('code').textContent;
    navigator.clipboard.writeText(code).then(() => {{
      const prev = btn.textContent;
      btn.textContent = '✅ 已复制';
      setTimeout(() => btn.textContent = prev, 1600);
    }});
  }}
  function openDrawer() {{
    document.getElementById('sidebar').classList.add('open');
    document.getElementById('drawerBackdrop').classList.add('open');
  }}
  function closeDrawer() {{
    document.getElementById('sidebar').classList.remove('open');
    document.getElementById('drawerBackdrop').classList.remove('open');
  }}
  document.addEventListener('keydown', (e) => {{
    if (e.key === 'Escape') {{
      document.getElementById('lightbox').classList.remove('open');
      closeDrawer();
    }}
  }});
  function toggleTheme() {{
    const root = document.documentElement;
    const toLight = root.getAttribute('data-theme') === 'dark';
    root.setAttribute('data-theme', toLight ? 'light' : 'dark');
    document.querySelectorAll('[data-theme-btn]').forEach((btn) => {{
      const compact = btn.closest('.mobile-bar');
      btn.textContent = toLight ? (compact ? '🌙 深色' : '🌙 切换深色') : (compact ? '☀️ 浅色' : '☀️ 切换浅色');
    }});
  }}

  // Scroll-spy active section highlighter
  (function initScrollSpy() {{
    const headings = Array.from(document.querySelectorAll('.content h2[id], .content h3[id]'));
    const tocLinks = new Map();
    document.querySelectorAll('.toc-list a[data-toc-id]').forEach((a) => {{
      tocLinks.set(a.getAttribute('data-toc-id'), a);
    }});
    if (!headings.length) return;
    let activeId = null;
    function updateActive() {{
      const offset = 110;
      let current = headings[0].id;
      for (const h of headings) {{
        if (h.getBoundingClientRect().top <= offset) {{
          current = h.id;
        }} else {{
          break;
        }}
      }}
      if (current === activeId) return;
      if (activeId && tocLinks.has(activeId)) tocLinks.get(activeId).classList.remove('active');
      activeId = current;
      const el = tocLinks.get(activeId);
      if (el) {{
        el.classList.add('active');
        el.scrollIntoView({{ block: 'nearest' }});
      }}
    }}
    window.addEventListener('scroll', updateActive, {{ passive: true }});
    updateActive();
  }})();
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
    web_body, toc_items = parse_markdown(md_text, embed_base64=False)
    INDEX_OUT.write_text(build_html(web_body, toc_items, default_theme="dark"), encoding="utf-8")
    icon_hits = web_body.count('class="game-icon')
    notable_cards = web_body.count('class="notable-card"')
    print(f"Built online page: {INDEX_OUT} ({INDEX_OUT.stat().st_size / 1024:.1f} KB)")
    print(f"Generated {len(toc_items)} sidebar TOC entries, {icon_hits} inline icons, {notable_cards} notable cards.")

    if args.export:
        DIST_DIR.mkdir(parents=True, exist_ok=True)
        standalone_body, standalone_toc = parse_markdown(md_text, embed_base64=True)
        standalone_html = DIST_DIR / "Fubgun_PoE2_1.0_暗影开荒攻略.html"
        standalone_html.write_text(build_html(standalone_body, standalone_toc, default_theme="dark", offline=True), encoding="utf-8")
        print(f"Exported standalone HTML: {standalone_html} ({standalone_html.stat().st_size / 1024:.1f} KB)")

        edge = next((p for p in EDGE_CANDIDATES if p.exists()), None)
        if edge:
            print_tmp = DIST_DIR / "_print_tmp.html"
            pdf_out = DIST_DIR / "Fubgun_PoE2_1.0_暗影开荒攻略.pdf"
            print_tmp.write_text(build_html(standalone_body, standalone_toc, default_theme="light", offline=True), encoding="utf-8")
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
