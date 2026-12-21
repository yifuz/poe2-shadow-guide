<div align="center">

# SHADOW · 暗影构筑总览

**《流放之路 2》1.0 · 四篇攻略，覆盖剧情开荒、陷阱终局与弓系转型。**

![Patch](https://img.shields.io/badge/PoE_2-1.0_CoW-d6ad60?style=flat-square)
![Language](https://img.shields.io/badge/简中正文-繁中游戏术语-689bd2?style=flat-square)

[陷阱开荒](https://yifuz.github.io/poe2-shadow-guide/index.html) · [终局陷阱](https://yifuz.github.io/poe2-shadow-guide/endgame.html) · [毒氣箭矢](https://yifuz.github.io/poe2-shadow-guide/gas-arrow.html) · [匕首开荒](https://yifuz.github.io/poe2-shadow-guide/dagger.html)

</div>

## 选择构筑

| 攻略 | 定位与核心体验 | 内容入口 | 作者原帖 |
| :--- | :--- | :--- | :--- |
| [陷阱开荒](https://yifuz.github.io/poe2-shadow-guide/index.html) | **Fubgun · 潛伏者**。五阶段推剧情，用 **冰凍陷阱** 创造窗口，再用 **震盪陷阱** 打爆发。 | [攻略原稿](guide.md) · [生成页面](index.html) | [Mobalytics](https://mobalytics.gg/poe-2/builds/shadow-league-starter-leveling-guide) |
| [终局陷阱](https://yifuz.github.io/poe2-shadow-guide/endgame.html) | **Fubgun · 潛伏者**。点出 **目標：馬雷葛蘿的工作坊** 后转型，刷图用 **彈片陷阱** 接 **虛無陷阱**，打首领用 **群集陷阱**。 | [攻略原稿](endgame.md) · [生成页面](endgame.html) | [Mobalytics](https://mobalytics.gg/poe-2/builds/fubgun-shadow-endgame-build-guide) |
| [毒氣箭矢](https://yifuz.github.io/poe2-shadow-guide/gas-arrow.html) | **Fubgun · 潛伏者**。**2026-12-20 五阶配置**。Starter 弓鞋起步 → Midgame 三珠宝致盲 → Endgame 双弓 → Uber endgame 低血 → Aspirational 毕业双捷。 | [攻略原稿](gas-arrow.md) · [生成页面](gas-arrow.html) | [Mobalytics](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow) |
| [匕首开荒](https://yifuz.github.io/poe2-shadow-guide/dagger.html) | **GuyThatDies · 刺客**。1–65 级练习潜行突进、穿刺抽取与双武器组切换。 | [攻略原稿](dagger.md) · [生成页面](dagger.html) | [Mobalytics](https://mobalytics.gg/poe-2/builds/shadow-daggers-league-starter) |

> 匕首篇整理自 2026-12-11 的 1.0 上线前理论构筑。46 级底材、第四升及少数新章节译名仍标注待核。

## 配置预览

<table>
<tr><th width="50%">陷阱开荒 · 52+ 级</th><th width="50%">终局陷阱 · 双武器组天赋</th></tr>
<tr><td><a href="index.html"><img src="images/tree_05_lvl_52_concussive.png" alt="52 级后震盪陷阱天赋树" width="100%"></a></td><td><a href="endgame.html"><img src="images/endgame/tree_01_endgame.png" alt="终局陷阱天赋树" width="100%"></a></td></tr>
<tr><th>毒氣箭矢 · Endgame 双弓天赋</th><th>匕首开荒 · 14–51 级技能</th></tr>
<tr><td><a href="gas-arrow.html"><img src="images/gas_arrow/tree_03_endgame.png" alt="毒氣箭矢 Endgame 双弓天赋树" width="100%"></a></td><td><a href="dagger.html"><img src="images/dagger/03_skills_lvl_14_51.png" alt="GuyThatDies 14–51 级技能配置" width="100%"></a></td></tr>
</table>

页面提供四篇切换、滚动目录、深浅主题、移动抽屉、可放大的天赋图与横向滚动的宽表。正文使用简体中文，关键术语附繁中名称与英文原名。

## 独立构建与离线导出

```text
poe2-shadow-guide/
├── guide.md       → index.html
├── endgame.md     → endgame.html
├── gas-arrow.md   → gas-arrow.html
├── dagger.md      → dagger.html
├── scripts/        # 四个独立构建器
├── images/
│   ├── tree_*.png  # 陷阱开荒天赋树
│   ├── icons/      # 开荒图标与公用资源
│   ├── endgame/    # 终局天赋树与图标
│   ├── gas_arrow/  # 毒氣箭矢天赋树与图标
│   └── dagger/     # 匕首截图与图标
└── dist/           # 本地离线 HTML 与 PDF
```

| 攻略 | 在线构建 | 离线导出 |
| :--- | :--- | :--- |
| 陷阱开荒 | `python scripts/build.py` | `python scripts/build.py --export` |
| 终局陷阱 | `python scripts/build_endgame.py` | `python scripts/build_endgame.py --export` |
| 毒氣箭矢 | `python scripts/build_gas_arrow.py` | `python scripts/build_gas_arrow.py --export` |
| 匕首开荒 | `python scripts/build_dagger.py` | `python scripts/build_dagger.py --export` |

在仓库根目录运行命令。常规构建需要 Python 3.10+，每个构建器读取自己的 Markdown 并写入对应页面，图标按路径复用。离线 HTML 内嵌图片，PDF 由本机 Edge 或 Chrome 生成，导出产物位于 `dist/`。

---

攻略原作归 **Fubgun / GuyThatDies**，截图来自对应 Mobalytics 构筑。游戏名称与美术资源归原权利人。译名与图标参考 [流亡 2 編年史 · PoE2DB](https://poe2db.tw/tw/)。
