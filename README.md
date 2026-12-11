<div align="center">

# SHADOW · 暗影开荒指南

**两位作者，两条路线。从海滩到剧情毕业。**

![Patch](https://img.shields.io/badge/PoE_2-1.0_CoW-d6ad60?style=flat-square)
[![Pages](https://img.shields.io/badge/GitHub_Pages-Live-67b896?style=flat-square&logo=github)](https://yifuz.github.io/poe2-shadow-guide/)
![Language](https://img.shields.io/badge/简中正文-繁中游戏术语-689bd2?style=flat-square)
![Builds](https://img.shields.io/badge/双流派-收录-a995d0?style=flat-square)

[阅读陷阱流](https://yifuz.github.io/poe2-shadow-guide/) · [阅读匕首流](https://yifuz.github.io/poe2-shadow-guide/dagger.html)

</div>

用简体中文讲清操作，以繁体中文游戏名称搭配英文原名检索。每篇指南都有分阶段连法、装备优先级、天赋路线、高清截图与剧情永久奖励。

## 选择你的开荒路线

| | 构筑 A · Fubgun | 构筑 B · GuyThatDies |
| :--- | :--- | :--- |
| **路线** | **潛伏者 · 陷阱流** | **刺客 · 匕首流** |
| **在线阅读** | [打开陷阱攻略 →](https://yifuz.github.io/poe2-shadow-guide/) | [打开匕首攻略 →](https://yifuz.github.io/poe2-shadow-guide/dagger.html) |
| **核心体验** | 陷阱铺场、冻结爆发，按等级切换技能 | 高机动潜行突进，穿刺与剧毒双武器组切换 |
| **适合偏好** | 喜欢提前布置、按阶段照表换装 | 喜欢贴身移动，愿意练潜行出手与穿刺抽取 |
| **维护方式** | 每日自动追踪 Fubgun 原帖同步 | 独立维护 Lv 1–65 匕首路线 |
| **内容入口** | [guide.md](guide.md) → [index.html](index.html) | [dagger.md](dagger.md) → [dagger.html](dagger.html) |
| **作者原帖** | [Fubgun / Mobalytics](https://mobalytics.gg/poe-2/builds/shadow-league-starter-leveling-guide) | [GuyThatDies / Mobalytics](https://mobalytics.gg/poe-2/builds/shadow-daggers-league-starter) |

### 新手开荒选哪套？

- **喜欢陷阱节奏**：从 Fubgun 路线开始，按阶段配置冻结与爆发连招。
- **更在意机动性**：选 GuyThatDies，重点练好“潜行出手 → 叠穿刺 → 抽取施毒”。
- **还没决定**：先看两篇的阶段总览与操作循环。两位作者对早期体验的判断不同，不宜混用技能、武器与天赋。

> 匕首篇整理自 2026-12-11 的 1.0 上线前理论构筑；46 级新底材、四升选择和少数新章节译名仍标注待核。实装变化以游戏与作者更新为准。

## 先看配置，再进游戏

<table>
<tr><th width="50%">Fubgun · 陷阱成型</th><th width="50%">GuyThatDies · 双武器组匕首</th></tr>
<tr><td><a href="https://yifuz.github.io/poe2-shadow-guide/"><img src="images/05_skills_lvl_52_plus.png" alt="Fubgun 52 级后技能配置" width="100%"></a></td><td><a href="https://yifuz.github.io/poe2-shadow-guide/dagger.html"><img src="images/dagger/03_skills_lvl_14_51.png" alt="GuyThatDies 14–51 级技能配置" width="100%"></a></td></tr>
<tr><td>物理陷阱转型与终段连法</td><td>夜刃清图、穿刺叠层与中毒结算</td></tr>
</table>

## 阅读体验

- **译名可对照**：PoE2DB 1.0 繁中名称、英文原名与游戏官方资源图标；匕首篇附核验入口。
- **查找够快**：固定目录、滚动高亮、阶段流程卡片、技能图标与显著天赋卡片。
- **电脑与手机都好读**：深浅主题、移动目录抽屉、截图点击放大、宽表横向滚动。
- **离线可用**：一键导出内嵌图片的 HTML 与适配打印的 PDF；匕首页可复制商店筛选正则。

## 两套指南，独立构建

```text
poe2-shadow-guide/
├── guide.md                 # Fubgun 内容，现有每日同步维护
├── index.html               # Fubgun 在线首页
├── dagger.md                # GuyThatDies 内容
├── dagger.html              # GuyThatDies 独立页面
├── scripts/
│   ├── build.py             # guide.md → index.html
│   └── build_dagger.py      # dagger.md → dagger.html
├── images/
│   ├── 01…07_*.png          # Fubgun 截图
│   ├── icons/               # 原有图标；匕首构建只读复用
│   └── dagger/
│       ├── 01…07_*.png      # 7 张 1440×900 截图
│       └── icons/           # 匕首新增图标，优先查找
└── dist/                    # 本地离线导出，不提交 Git
```

| 更新对象 | 只编辑 | 在线构建 | 离线导出 |
| :--- | :--- | :--- | :--- |
| Fubgun | `guide.md` 与原有素材 | `python scripts/build.py` | `python scripts/build.py --export` |
| GuyThatDies | `dagger.md` 与 `images/dagger/` | `python scripts/build_dagger.py` | `python scripts/build_dagger.py --export` |

两个构建器相互独立，匕首构建不导入或运行 `build.py`，不会写入 `guide.md`、`index.html` 或原有图标。Fubgun 每日同步继续沿用原流程；匕首更新只生成 `dagger.html`，README 仅提供双构筑导航。

常规构建仅需 Python 3.10+；PDF 导出还需脚本可找到本机 Edge / Chrome。匕首离线文件为 `GuyThatDies_PoE2_1.0_暗影匕首开荒攻略.html` 与 `.pdf`，存放于 `dist/`。

---

攻略原作归 **Fubgun / GuyThatDies**；截图来源为对应 Mobalytics 构筑。游戏名称与美术资源归原权利人，译名及图标参考 [流亡 2 编年史 · PoE2DB](https://poe2db.tw/tw/)。本仓库为中文整理与阅读页面。

