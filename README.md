# Fubgun《流放之路 2》1.0 暗影开荒攻略

> **在线阅读地址（可直接发给小伙伴，手机 / 电脑自适应）：**
> https://yifuz.github.io/poe2-shadow-guide/

本仓库整理并维护海外 PoE 主播 **Fubgun** 的《流放之路 2》（Path of Exile 2）1.0 版本 **暗影刺客（潛伏者）陷阱开荒攻略**，采用 **简体中文攻略正文 + 繁体中文游戏内专有名词**（附英文原名），适合简中读者在繁中客户端开荒查阅。

## 目录结构

```text
poe2-shadow-guide/
├── guide.md          # 完整攻略 Markdown 底稿（后续更新直接编辑这里）
├── index.html        # GitHub Pages 在线网页（由 scripts/build.py 自动生成）
├── images/           # 原站装备、各阶段技能连法与天赋树高清截图
├── scripts/
│   └── build.py      # 一键构建脚本（生成 index.html，也支持导出离线 HTML / PDF）
└── dist/             # 本地导出产物（不提交到 Git）
```

## 后续更新流程

每当 Fubgun 在 [Mobalytics 原帖](https://mobalytics.gg/poe-2/builds/shadow-league-starter-leveling-guide) 更新天赋树、昇華顺序或终局构筑时：

1. 修改 `guide.md`（如有新截图放到 `images/` 目录）。
2. 重新生成在线主页：
   ```bash
   python scripts/build.py
   ```
   如需顺便生成离线单文件 HTML 与 PDF 到 `dist/`：
   ```bash
   python scripts/build.py --export
   ```
3. 提交并推送到 GitHub，`https://yifuz.github.io/poe2-shadow-guide/` 将自动刷新：
   ```bash
   git add .
   git commit -m "Update Fubgun shadow guide"
   git push
   ```
