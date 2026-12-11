# GuyThatDies《流放之路 2》1.0 暗影匕首开荒完整攻略

> [!IMPORTANT]
> **版本与状态｜2026-12-11**
> - 作者：**GuyThatDies**；原题：[1.0] The ULTIMATE Shadow Leveling Build。
> - 适用版本：Path of Exile 2 **1.0 CoW（Conquerors of Wraeclast）**；暗影刺客（Shadow）→ **刺客**（Assassin），另有 **潛伏者**（Infiltrator） 备选。
> - 原文：[Mobalytics 匕首开荒指南](https://mobalytics.gg/poe-2/builds/shadow-daggers-league-starter)；视频：[Assassin. Dagger. Here's How and Why](https://www.youtube.com/watch?v=99jS_qMPkX8)。
> - **这是 1.0 上线前的理论构筑（theorycrafted）**，并非通关实测承诺。本文保留作者 Lv 1–65 路线；46 级新武器底材、四升与部分地图名称仍待确认。
> - 正文使用简体中文，游戏名词优先采用 [PoE2DB 繁中数据库](https://poe2db.tw/tw/) 当前译名。未能核实的项目保留英文并标记，不把暂译当作官方名称。数值与路线以作者提供的 2026-12-11 摘录为基准；数据库差异另行说明。

## 一、开荒核心思路：为什么选匕首流 + 阶段总览

这套路线把清图和单体拆成两件事：**潜行中的匕首突进负责赶路与清怪，穿刺叠层、抽取与中毒负责打硬目标。** 先用 **虛空匕首**（Ethereal Knives） 建立穿刺，再用 **毒蛇打擊**（Viper Strike） 抽取并施毒；6 级起由 **夜刃**（Blade of Night） 承担清图，14 级补 **詛亡低語**（Whispers of the Damned）。

### 为什么选匕首而不是陷阱？

GuyThatDies 的判断是：早期陷阱范围很小，拿到震懾陷阱（Concussive Trap）前单体较弱；匕首攻击自带突进，前后期剧情的单体都强。两位作者的开荒偏好不同，本页保留 GuyThatDies 的匕首路线，读者可按操作习惯选择。

扩展阅读：[1.0 匕首与陷阱技能对照](https://vaal.tools/release-1-0/dagger-trap-skills/) · [剧情与赛季机制奖励速查](https://mobalytics.gg/poe-2/guides/league-mechanic-campaign-reward-cheat-sheet)。

```mermaid
flowchart LR
 A["1级海滩双持起步"] --> B["1–5级 毒蛇打擊 + 虛空匕首"]
 B --> C["6–13级 夜刃清图 + 穿刺爆发"]
 C --> D["14–51级 双武器组切换 + 詛亡低語"]
 D --> E["52–65级 刺客昇華成型 + 毒 / 穿刺拉满"]
```

> [!TIP]
> **潜行施放规则**：不要开着 **暗影斗篷**（Shroud） 直接贴怪，把潜行撞破！务必在潜行中放出 **夜刃**（Blade of Night） 与 **虛空匕首**（Ethereal Knives），才能吃到对应的增伤、加速和位移收益。
> **双武器组绑定锁武器**：把同一对匕首锁定在两套武器组中，再按技能指定武器组；切的是天赋专精，不需要买两对武器。操作见 [作者 Twitch 锁武器演示](https://www.twitch.tv/guythatdies/clip/GleamingSillyPidgeonPanicBasket-2cMix7qVLse_R9dO)。海滩先在组 2 放陷阱，正式切组体系建立后再改锁定。

## 二、装备、武器换代、商店正则与词缀优先级

![装备、药剂与词缀优先级总览](images/dagger/01_equipment_overview.png)

### 一键复制商店筛选正则

把下方完整一行复制到商店搜索框，连同引号一起保留。此正则按英文物品词条设计；繁中客户端先确认实际匹配结果。

```text
"!(uiv)" "dagger|mov|[egdl] da.* to a"
```

### 匕首底材换代与制作

| 角色等级 | 推荐底材 | 行动 |
| :--- | :--- | :--- |
| 1 | **玻璃利片**（Glass Shank） | 海滩获取两把，先不装备第一把 |
| 5 | **巫婆小刀**（Crone Knife） | 到店比较总伤害，找点伤升级 |
| 10 | **簡易匕首**（Simple Dagger） | 维持双持；留意高物理伤害 |
| 16 | **剝皮刀**（Skinning Knife） | 第二章的重要换代 |
| 33 | **黑曜石匕首**（Obsidian Dagger） | 中期重新检查武器伤害 |
| 46 | 1.0 新底材待定 | 作者未指定，按实际可用底材挑高伤武器 |

制作步骤参考 [剧情攻击武器制作指南](https://mobalytics.gg/poe-2/guides/campaign-martial-weapon-crafting)。等级表示检查换装的时点，不必为了底材名字换掉一把伤害更高的旧武器。

| 部位 | 第一章 Lv 1–13 | 第二至六章 Lv 14–65 | 词缀优先级 |
| :--- | :--- | :--- | :--- |
| 双持匕首 | 玻璃利片 → 巫婆小刀 → 簡易匕首 | 剝皮刀 → 黑曜石匕首 → 46 级待定 | %物理伤害 / 物理点伤 > 闪电点伤 > +近战技能等级 > 火焰 / 冰冷点伤 |
| 鞋子 | **粗糙脛甲**（Rough Greaves） | **縫紉輕鞋**（Threaded Shoes）（16 级，闪避 + 护盾，目标 15% 移速） | 移动速度 > 抗性 / 生命 / 防御 |
| 头盔 | **鏽蝕巨盔**（Rusted Greathelm） | **風帽之面**（Hooded Mask） | 抗性 / 生命 / 防御 |
| 胸甲 | 以护甲底材过渡 | **修士裝束**（Marabout Garb） | 抗性 / 生命 / 闪避与能量护盾 |
| 手套 | **結實長手套**（Stocky Mitts） | **麻布裹手**（Linen Wraps） | 物理点伤 > +近战技能等级 > 闪电点伤 > 火冰点伤 > 攻速 > 抗性 / 生命 / 防御 |
| 戒指 | **鍛鐵戒指**（Iron Ring） ×2 | **紅玉戒指**（Ruby Ring） + **黃玉戒指**（Topaz Ring） | 物理点伤 > 闪电点伤 > 火冰点伤 > 抗性 / 生命 |
| 项链 | 按掉落补属性 | **琥珀護身符**（Amber Amulet） | +近战技能等级 > 生命 / 抗性 |
| 腰带 | **生皮腰帶**（Rawhide Belt） | **生皮腰帶**（Rawhide Belt） | 抗性 / 生命 |
| 生命药剂 | **良質生命藥劑**（Greater Life Flask）（10 级） | **巨大生命藥劑**（Gargantuan Life Flask）（40 级） | 及时升级回复能力 |
| 魔力药剂 | **良質魔力藥劑**（Greater Mana Flask）（10 级） | **巨大魔力藥劑**（Gargantuan Mana Flask）（40 级） | 保持续航 |
| 护符 | **藍玉護符**（Sapphire Charm）（5 级，冰冷击中触发） | 藍玉護符 + **解凍護符**（Thawing Charm）（12 级，冰冻时触发） | 按可用护符槽配置 |

### 伤害如何成长（How it Scales）

第一章偏向护甲装，第二章起逐步换成闪避 + 能量护盾。生命、抗性与移动速度仍优先，不必为了防御底材强行降档。

**先看伤害总值，再看类型。** 例如 1–10 闪电点伤的平均值是 5.5，高于 2–3 物理点伤的 2.5；早期不要因为写着“物理”就错过更大的升级。**夜刃**（Blade of Night） 清图能利用各类伤害；单体主要依靠 **穿刺（Impale）+ 中毒（Poison）**，武器成熟后仍优先堆物理。

## 三、分阶段技能连法、获取路线与实战手法（Lv 1–65）

### 海滩双持小技巧

1. 从僵尸拿到第一把匕首，**先不要装备**。
2. 在检查点重生，再拿第二把匕首，然后双持。
3. 后面的箱子取 **暗影斗篷**（Shroud），另一箱拿 **編籠陷阱**（Basket Trap），放在武器组 2。
4. 用 **破片陷阱**（Shrapnel Trap） 配合匕首普通攻击打浮腫磨坊主（Bloated Miller）。

[作者海滩双持 Shorts 演示](https://youtube.com/shorts/Y98L5GjEa8o)。这是作者的开服前技巧，若上线后检查点不再补发物品，正常单持推进即可。

### 阶段 1：1–13 级（第一章）

**属性：力量 10 / 敏捷 20 / 智慧 10；精魂 30。** 表内 ①–⑨ 是全局辅助宝石获取优先级，不是插槽编号。宝石不足时按编号补齐。

![1–13 级技能连法与武器组](images/dagger/02_skills_lvl_1_13.png)

| 技能 | 武器组 / 资源 | 辅助连接 |
| :--- | :--- | :--- |
| **暗影斗篷**（Shroud） | 匕首；两组可用 | **隱藏**（Conceal） ⑦ |
| **閃電之捷**（Herald of Thunder） | 精魂 30 | **元素武裝 I**（Elemental Armament I） ⑧ + **集中範圍**（Concentrated Area） ⑨ |
| **毒蛇打擊**（Viper Strike） | 武器组 1 | **遞增之毒**（Escalating Poison） ① + **集中範圍**（Concentrated Area） ⑤ |
| **虛空匕首**（Ethereal Knives） | 武器组 2 | **野性殘暴 I**（Brutality I） ② + **撤退 I**（Retreat I） ⑥ |
| **夜刃**（Blade of Night） | 武器组 1 | **閃電同調**（Lightning Attunement） ③ + **亢奮**（Innervate） ④ |
| **染疫齊射**（Pestilent Volley） | 武器组 1 | 暂无 |

**技能升级优先级**：**毒蛇打擊**（Viper Strike） > **夜刃**（Blade of Night） > **虛空匕首**（Ethereal Knives） > **染疫齊射**（Pestilent Volley）。

### 第一章逐区域技能与辅助获取清单

下表的 1 / 2 / 3 / 4 是**未切割技能宝石等级**，不是角色等级。例如 3 级宝石对应角色 6 级的技能解锁，切勿在角色 3 级就寻找夜刃。

| 宝石等级 | 来源 | 选择 / 升级 |
| :--- | :--- | :--- |
| 1 | **倫利**（Renly） | **毒蛇打擊**（Viper Strike） |
| 1 | **皆伐**（Clearfell） | **虛空匕首**（Ethereal Knives） |
| 2 | **吞噬獸**（Devourer） | 升级毒蛇打擊 |
| 2 | **荊棘懼怪**（Brambleghast） | 升级虛空匕首 |
| 3 | **鐵鏽之王**（The Rust King） | **夜刃**（Blade of Night） |
| 3 | **纏縛陰林**（The Grim Tangle） 赛季机制 | **染疫齊射**（Pestilent Volley） |
| 3 | **無盡悲歌的拉克朗**（Lachlann） | **猛撲**（Pounce）（额外机动选择） |
| 4 | **奧格姆農地**（Ogham Farmlands） Crop Circle（麦田圈事件） | 按优先级升级毒蛇打擊、夜刃、虛空匕首 |

| 顺序 | 第一章辅助来源 | 分配 |
| :--- | :--- | :--- |
| ① | **泥沼陋居**（Mud Burrow） · **吞噬獸**（Devourer） | 遞增之毒 → 毒蛇打擊 |
| ② | **葛瑞爾林**（The Grelwood） · **忘卻女巫．阿瑞涅**（Areagne） | 野性殘暴 I → 虛空匕首 |
| ③ | **配偶的墓室**（Tomb of the Consort） · Haunted Treasure | 閃電同調 → 夜刃 |
| ④ | **政務官陵墓**（Mausoleum of the Praetor） · Forgotten Riches | 亢奮 → 夜刃 |
| ⑤ | **獵場**（Hunting Grounds） · Dryad Ritual | 集中範圍 → 毒蛇打擊 |
| ⑥ | **奧格姆村**（Ogham Village） · **劊子手**（The Executioner） | 撤退 I → 虛空匕首 |
| ⑦ | **宅第壁壘**（Manor Ramparts） · Gallows | 隱藏 → 暗影斗篷 |
| 精魂 | 第一章精魂宝石（弗雷索恩 · 迷霧之王） | 閃電之捷；再补辅助 ⑧ 元素武裝 I、⑨ 集中範圍 |

### 第一章实战循环

**1–5 级清图**：**暗影斗篷**（Shroud） → **虛空匕首**（Ethereal Knives） → **毒蛇打擊**（Viper Strike）。

**还没有虛空匕首时的单体**：**破片陷阱**（Shrapnel Trap） 叠穿刺 → **毒蛇打擊**（Viper Strike） 施毒并抽取穿刺。

**有虛空匕首后的单体**：**暗影斗篷**（Shroud） → **虛空匕首**（Ethereal Knives） ×2 → **毒蛇打擊**（Viper Strike）。

**6–13 级清图**：**暗影斗篷**（Shroud） → **夜刃**（Blade of Night） → 再开暗影斗篷 → 再用夜刃。如果不能一击清怪，在夜刃前补虛空匕首叠穿刺。

**6–13 级单体**：**夜刃**（Blade of Night） 挂黑暗减益 → **暗影斗篷**（Shroud） → **虛空匕首**（Ethereal Knives） ×2–3 → **毒蛇打擊**（Viper Strike） ×2–3 → **染疫齊射**（Pestilent Volley）。别在需要潜行强化的技能出手前撞到敌人。

### 阶段 2：14–51 级（第二至四章）

**属性：力量 10 / 敏捷 35 / 智慧 20；精魂 30。** ①–⑭ 为本阶段重新排列后的全局辅助优先级；换阶段时按新表补孔与升级。

![14–51 级完整技能配置](images/dagger/03_skills_lvl_14_51.png)

| 技能 | 武器组 / 资源 | 辅助连接 |
| :--- | :--- | :--- |
| **暗影斗篷**（Shroud） | 匕首；两组可用 | **隱藏**（Conceal） ⑥ + **恢復 I**（Second Wind I） ⑨ |
| **閃電之捷**（Herald of Thunder） | 精魂 30 | **元素武裝 I**（Elemental Armament I） ⑦ + **集中範圍**（Concentrated Area） ⑧ |
| **毒蛇打擊**（Viper Strike） | 武器组 1 | **遞增之毒**（Escalating Poison） ① + **集中範圍**（Concentrated Area） ④ + **致命毒藥 I**（Deadly Poison I） ⑪ |
| **虛空匕首**（Ethereal Knives） | 武器组 2 | **野性殘暴 II**（Brutality II） ⑩ + **撤退 I**（Retreat I） ⑤ + **審慎**（Deliberation） ⑬ |
| **夜刃**（Blade of Night） | 武器组 1 | **閃電同調**（Lightning Attunement） ② + **亢奮**（Innervate） ③ + **增幅光環 I**（Magnified Area I） ⑭ |
| **染疫齊射**（Pestilent Volley） | 武器组 1 | 暂无 |
| **詛亡低語**（Whispers of the Damned） | 原作者未指定固定组 | **增幅光環 I**（Magnified Area I） ⑫ |

**技能升级优先级**：毒蛇打擊 > 夜刃 > 虛空匕首 > 染疫齊射 > 詛亡低語。

### 第二至四章宝石与低階工匠石路线

| 阶级 / 类型 | 来源 | 用途 |
| :--- | :--- | :--- |
| 5 级技能宝石 | **蕾堤絲**（Leitis） | **詛亡低語**（Whispers of the Damned）（角色 14 级阶段） |
| 5 级技能宝石 | **札卡**（Zarka） | 按上述优先级，补当前落后的技能 |
| 二阶辅助 1 | **瓦斯提里郊區**（Vastiri Outskirts） · Raided Camp | 恢復 I → 暗影斗篷 |
| 二阶辅助 2 | **乳齒象惡地**（Mastodon Badlands） · Effigy | 野性殘暴 II → 虛空匕首 |
| 二阶辅助 3 | 乳齒象惡地完成奖励 | 致命毒藥 I → 毒蛇打擊；孔位用掩埋神殿赛季机制给的 **低階工匠石**（Lesser Jeweller's Orb） |
| 二阶辅助 4 | **掩埋神殿**（Buried Shrines） 完成奖励 | 增幅光環 I → 詛亡低語 |
| 二阶辅助 5 | **泰坦石窟**（Titan Grotto） 完成奖励 | 增幅光環 I → 夜刃；低階工匠石来自第四章 **金氏島**（Isle of Kin） |
| 三阶辅助 1 | **劇毒墓穴**（Venom Crypts） · Rare Sarcophagus | 審慎 → 虛空匕首；低階工匠石来自 **風沙沼澤**（Sandswept Marsh） |

> [!NOTE]
> **1.0 灵活选项**：22 级可在武器组 2 用 **劇毒陷阱**（Poison Trap） 协助破甲。31 级可加入 **觸電陷阱**（Electrocution Trap） 让穿刺带电，并连接 **亢奮**（Innervate）；1.0 用被辅助技能造成感电或触电后，获得相当于伤害 25% 的额外闪电伤害，持续 5 秒，收益作用于自己的其他技能。
> **阿札克泥沼**（The Azak Bog） 的精魂宝石：如果夜刃仍能一击清怪，选 **幽冥血契**（Grim Bargain）；也可选 **瘟疫之捷**（Herald of Plague），舍弃夜刃 / 閃電之捷的清图组合。它们是替换分支，不要求同时启用。

**清图**仍是暗影斗篷 → 夜刃，伤害不足先补虛空匕首。**单体**改为：夜刃 → 暗影斗篷 → 虛空匕首 ×2–3 → **詛亡低語** → 毒蛇打擊 ×2–3 → 染疫齊射。低语放在毒蛇打击之前，其余节奏不变。

### 阶段 3：52–65 级（第五至六章）

![52–65 级技能配置](images/dagger/04_skills_lvl_52_65.png)

沿用 14–51 级的连法、优先级与清图 / 单体循环，不要求重新购买整套宝石。主要成长来自天赋从 **19 个显著节点扩展到 28 个**，以及通过 **60 级巴雅（Barya）** 完成第二、第三次昇華，点出 **魂魄蒐集者**（Soul Collector）。巴雅的正式物品名称需以实际试炼门票为准。

## 四、天赋树、双武器组切换与昇華路线

````carousel
![第一章：前四个核心天赋](images/dagger/05_passive_tree_act1.png)
![第二至四章：双武器组专精路线](images/dagger/06_passive_tree_act2_4.png)
````

### 双武器组天赋分配机制

把同一对匕首锁在两套武器组上，技能切换时使用不同的武器组天赋。普通天赋两组共用；武器组专属点只在对应组生效，不能把两个组的专属收益相加计算。

| 武器组 | 绑定技能 | 专属天赋方向 |
| :--- | :--- | :--- |
| 武器组 1 | **毒蛇打擊**（Viper Strike） / **夜刃**（Blade of Night） / **染疫齊射**（Pestilent Volley） | 中毒、穿刺抽取；负责近战攻击与结算 |
| 武器组 2 | **虛空匕首**（Ethereal Knives） | 穿刺幅度、投射物、物理伤害；负责穿刺建立 |

### 第一章核心显著天赋（1–4）

1. **靈巧雙手**（Nimble Hands）：+5 敏捷与智慧；技能速度提高 8%
2. **弱點**（Weak Points）：异常状态持续时间提高 10%；过去 8 秒施加过异常状态则伤害提高 16%；过去 8 秒抽取过穿刺则伤害提高 16%
3. **連續攻擊**（Concussive Attack）：攻击伤害提高 25%；晕眩累积提高 15%
4. **來自暗影**（From the Shadows）：伏擊技能伤害提高 30%；近期打破潜行后闪避提高 30%；潜行期间移动速度提高 6%
### 第二至四章追加显著天赋（5–19）

5. **無盡苦痛**（Lasting Anguish）：25% 滿溢（Surpassing）几率额外抽取一次穿刺；过去 8 秒每抽取一次穿刺，使生命再生率降低 20%
6. **洞察麻煩**（Eye for Trouble）：对高度警戒（High Alert）敌人的伤害提高 30%；击杀高度警戒敌人获得的药剂充能提高 30%
7. **潰爛傷口**（Festering Wounds）：目标每有一层穿刺，中毒幅度提高 1%；中毒持续时间提高 20%
8. **組織切除**（Necrosectomy）：目标每有一层腐坏中毒（Necrotic Poison），穿刺幅度提高 15%，最多 45%
9. **黑暗之債**（A Debt to Darkness）：最大黑暗 +5；幽影（Shade）持续时间提高 20%
10. **拷問者的快感**（Torturer's Thrill）：过去 8 秒每抽取一次穿刺，穿刺幅度提高 4%，最多 40%
11. **活體解剖**（Vivisection）：可对目标施加的穿刺上限 +5
12. **致盲打擊**（Blinding Strike）：攻击伤害提高 20%；致盲效果提高 10%；晕眩累积提高 10%
13. **致殘毒素**（Crippling Toxins）：中毒幅度提高 25%；攻击击中中毒敌人时有 25% 几率造成瘫痪
14. **低容忍**（Low Tolerance）：对未中毒目标施加的中毒幅度提高 60%
15. **灌注之刃**（Infused Edge）：击杀受腐坏中毒影响的敌人时回复 2% 最大魔力；中毒持续时间提高 15%
16. **手裏劍**（Shuriken）：25% 滿溢几率额外抽取一次穿刺；目标穿刺上限 +2
17. **砥礪之刃**（Honed Blade）：对稀有与传奇敌人的击中伤害提高 50%；命中值提高 15%
18. **風格轉換**（Stylebender）：物理伤害提高 25%；力量 +10；对受异常状态影响的目标，击中破除的护甲提高 30%
19. **撼敵之掌**（Staggering Palm）：物理伤害提高 25%；击退距离提高 25%；目眩幅度提高 25%
### 第五至六章扩展显著天赋（20–28）

作者后期树对第 15–17 项略有重排；此处沿用前期编号便于对照，并列出新增九项。连接与武器组分配以阶段截图为准，编号不代表可以跳过连接的小点。

20. **遞增毒素**（Escalating Toxins）：近期每施加一次中毒，中毒持续时间提高 10%，最多 100%
21. **蓄積毒素**（Building Toxins）：目标可承受的中毒层数 +1；中毒持续时间降低 20%
22. **影行**（Shadewalk）：敏捷与智慧 +5；魔力再生率提高 15%；移动速度提高 4%
23. **正念覺察**（Mindful Awareness）：闪避提高 24%；最大能量护盾提高 24%
24. **殺手本能**（Killer Instinct）：对满血目标的攻击伤害提高 40%；对低血目标的攻击伤害提高 60%
25. **審慎計畫**（Careful Planning）：技能速度提高 5%；冷却恢复率提高 15%
26. **風箏高手**（Kite Runner）：投射物速度提高 15%；投射物伤害提高 15%；移动速度提高 3%
27. **物質固化**（Material Solidification）：获得相当于伤害 8% 的额外物理伤害；完全破甲效果提高 15%
28. **偷取毒素**（Leeching Toxins）：中毒幅度提高 30%；击杀中毒敌人时回复 3% 最大生命
> [!NOTE]
> 上述数值逐项保留作者摘录。Staggering Palm 页面同时收录同名技能和显著天赋；此处采用天赋条目的图标。其余节点可从末尾术语表进入 PoE2DB 核对。

### 昇華路线：刺客主推，潛伏者备选

![刺客昇華顺序与备选](images/dagger/07_ascendancy.png)

1. **普洛斯彼羅之刃**（Prospero's Blade）：解锁靈魂契約（Soul Contracts）；传奇头目掉落普洛斯彼羅之幣；最多装备 2 枚。击败芭芭拉（Balbala）完成一升后先点，体验硬币机制
2. **死神之觸**（Reaper's Touch）：对稀有与传奇敌人造成 15% 更多伤害；击杀稀有或传奇敌人时，按其威能（Power）获得等量死神之觸。作者计划在 60 级巴雅补二升
3. **魂魄蒐集者**（Soul Collector）：击杀敌人时，按其威能获得等量连杀（Killstreak）；60 级巴雅完成三升后补齐
4. **靈巧幽影**（Elusive Shade）：预计四升选择，仍属计划；赋予步入陰影，潜行期间偏斜所有击中。作者描述为自动潜行及 2 秒不被侦测，具体触发以技能说明为准
如果更重视第一次试炼后的稳定 Boss 伤害，可先点死神之觸，再补硬币分支。**驚恐（Haunted）** 会强化你的持续伤害效果，不是直接提高所有击中伤害。

1. **目標：馬雷葛蘿的工作坊**（Maligaro's Workshop）：潛伏者备选：神经毒素（Neurotoxin）方向
2. **馬雷葛蘿的完美**（Maligaro's Perfection）：潛伏者备选：增加穿刺抽取收益
## 五、全章节剧情永久奖励速查表（Act 1–6 & 间章）

这些表按作者摘录列出。**第五、六章与间章保留为各自清单，不据此推断新版流程一定需要全部重复完成。** 未核实的新区域 / 事件保留英文；奖励取舍不明确时标记 Not Specified，不替作者选。

### 可选永久奖励

| 章节 | 区域 / 任务 | 作者选择或候选 |
| :--- | :--- | :--- |
| Act 2 | **泰坦之谷**（Valley of the Titans） | 30% 护符充能 / +1 护符槽 |
| Act 3 | **劇毒墓穴**（Venom Crypts） | 25% 晕眩门槛 |
| Act 4 | **瓦卡帕努島**（Whakapanu Island） | 全域护甲 / 闪避 / 能量护盾提高 30% |
| Act 4 | **亡者之殿**（Halls of the Dead） · **塔赫亞的考驗**（Tawhoa） / **塔薩里奧的考驗**（Tasalio） / **拿馬乎的考驗**（Ngamahu） | 对应 +5% 闪电 / 冰冷 / 火焰抗性 |
| Act 4 | **廢棄監獄**（Abandoned Prison） | 药剂生命回复量提高 30% |
| Act 4 | **部落藥術**（Tribal Medicine） | Not Specified：作者未指定 |
| 间章 | **Qimah**〔繁中待核〕 · Tabana’s Pillar | Not Specified：作者未指定 |

### 武器组技能点（每项 +2）

| 章节 | 地点 / 目标 | 永久奖励 |
| :--- | :--- | :--- |
| Act 1 | **獵場**（Hunting Grounds） · **鴉鈴**（Crowbell） | +2 武器组技能点 |
| Act 1 | **奧格姆農地**（Ogham Farmlands） · Una’s Hut（烏娜的小屋） | +2 |
| Act 2 | **凱斯城**（Keth） · **蟒蛇女王．卡巴拉**（Kabala） | +2 |
| Act 2 | **戴斯哈**（Deshar） · Final Letter（最后的信） | +2 |
| Act 3 | **叢林遺跡**（Jungle Ruins） · **神威銀拳**（Mighty Silverfist） | +2 |
| Act 3 | **阿戈拉**（Aggorat） · Blood Sacrifice（鲜血献祭） | +2 |
| Act 4 | **旅程之末**（Journey's End） · **哈特林統帥**（Captain Hartlin） | +2，并获得 13 级技能宝石 |
| Act 4 | **亡者之殿**（Halls of the Dead） · **白之亞瑪**（Yama the White） | +2 |
| Act 5 | **逸樂之窟**（Den of Pleasure） · **Theater of Flesh**〔繁中待核〕 | +2 |
| Act 5 | **衛士角鬥場**（Grand Arena） · **特拉特斯獨眼巨人．薩克斯**（Thrax） | +2 |
| Act 6 | **歐莉雅娜之夢**（Oriana's Dream） · **Church of the Fractured**〔繁中待核〕 | +2 |
| 间章 | **Wolvenhold**〔繁中待核〕 · **Oswin**〔繁中待核〕 | +2 |
| 间章 | **Khari Crossing**〔繁中待核〕 · **Akthi**〔繁中待核〕 与 **Anundr**〔繁中待核〕 | +2 |
| 间章 | **Howling Caves**〔繁中待核〕 · **Abominable Yeti**〔繁中待核〕 | +2 |

### 角色永久提升

| 章节 | 区域 / 目标 | 奖励 |
| :--- | :--- | :--- |
| Act 1 | **皆伐**（Clearfell） · **腐敗獸群．貝伊拉**（Beira of the Rotten Pack） | +10% 冰冷抗性 |
| Act 1 | **弗雷索恩**（Freythorn） · **迷霧之王**（The King in the Mists） | +30 精魂 |
| Act 1 | **奧格姆宅第**（Ogham Manor） · **存活儀式．燭光**（Candlemass） | +20 最大生命 |
| Act 2 | **戴斯哈尖塔**（Spires of Deshar） · **卡洛翰的姐妹**（Sisters of Garukhan） | +10% 闪电抗性 |
| Act 3 | **吉卡尼的機械迷城**（Jiquani's Machinarium） · **遺忘的黑顎**（Blackjaw） | +10% 火焰抗性 |
| Act 3 | **阿札克泥沼**（The Azak Bog） · **沼澤女巫．尹娜杜克**（Ignagduk） | +30 精魂 |
| Act 3 | **熔岩寶庫**（The Molten Vault） | 解锁重铸台（Reforging Bench） |
| Act 4 | **悉妮蔻拉之眼**（Eye of Hinekora） · **Navali's Rest**〔繁中待核〕 | 最大魔力提高 5% |
| Act 5 | **凋落陵墓**（Blighted Crypt） · **Source of the Blight**〔繁中待核〕 | +40 精魂 |
| 间章 | **Khari Crossing**〔繁中待核〕 · Molten Shrine | 最大生命提高 5% |
| 间章 | **Kriar Village**〔繁中待核〕 · **迷失長矛．萊塔拉**（Lythara） | +40 精魂 |

## 六、常见问题（FAQ）与繁中 / 英文术语速查表

### 野性殘暴 I 还会禁用混沌伤害吗？

**1.0 已不再禁止混沌伤害。** 当前效果是获得相当于伤害 25% 的额外物理伤害，造成 50% 更少元素伤害；II 为 30% 额外物理伤害。不要照搬旧版“无法造成混沌”的结论。[PoE2DB 1.0 野性殘暴 I](https://poe2db.tw/tw/Brutality_I)。

### 清图不顺、Boss 不掉血，先检查什么？

- 潜行是否被走路贴怪提前打破？先保证暗影斗篷之后在潜行中出手。
- 武器是否落后？早期较大的总点伤通常胜过很小的物理点伤。
- 虛空匕首是否绑定组 2、毒蛇打擊是否绑定组 1？两套专属天赋不要配反。
- 是否先叠穿刺再抽取？14 级起，毒蛇打擊前记得补詛亡低語。
- 伤害不足以一击清图时，先用虛空匕首铺穿刺，再接夜刃。

### 为什么部分名字与旧攻略不同？

PoE2DB 当前将 Blade of Night 译为 **夜刃**、Whispers of the Damned 译为 **詛亡低語**、Magnified Area I 译为 **增幅光環 I**，与旧译或直译不同。本页保留英文作为稳定检索入口，不改动另一篇 Fubgun 攻略。

### 完整术语速查与核验入口

“已核”表示已取得 PoE2DB 当前繁中条目，不意味着理论构筑已实测。没有独立确认的名称标为待核，尤其新章节任务事件。图标来自各条目使用的游戏资源，不使用 BlankGem 占位图。

### 技能对照

| 繁中名称 | 英文原名 | 核验入口 |
| :--- | :--- | :--- |
| 夜刃 | Blade of Night | [已核](https://poe2db.tw/tw/Blade_of_Night) |
| 染疫齊射 | Pestilent Volley | [已核](https://poe2db.tw/tw/Pestilent_Volley) |
| 詛亡低語 | Whispers of the Damned | [已核](https://poe2db.tw/tw/Whispers_of_the_Damned) |
| 閃電之捷 | Herald of Thunder | [已核](https://poe2db.tw/tw/Herald_of_Thunder) |
| 瘟疫之捷 | Herald of Plague | [已核](https://poe2db.tw/tw/Herald_of_Plague) |
| 幽冥血契 | Grim Bargain | [已核](https://poe2db.tw/tw/Grim_Bargain) |
| 猛撲 | Pounce | [已核](https://poe2db.tw/tw/Pounce) |
| 劇毒陷阱 | Poison Trap | [已核](https://poe2db.tw/tw/Poison_Trap) |
| 暗影斗篷 | Shroud | [已核](https://poe2db.tw/tw/Shroud) |
| 毒蛇打擊 | Viper Strike | [已核](https://poe2db.tw/tw/Viper_Strike) |
| 虛空匕首 | Ethereal Knives | [已核](https://poe2db.tw/tw/Ethereal_Knives) |
| 破片陷阱 | Shrapnel Trap | [已核](https://poe2db.tw/tw/Shrapnel_Trap) |
| 觸電陷阱 | Electrocution Trap | [已核](https://poe2db.tw/tw/Electrocution_Trap) |

### 辅助宝石对照

| 繁中名称 | 英文原名 | 核验入口 |
| :--- | :--- | :--- |
| 遞增之毒 | Escalating Poison | [已核](https://poe2db.tw/tw/Escalating_Poison) |
| 撤退 I | Retreat I | [已核](https://poe2db.tw/tw/Retreat_I) |
| 閃電同調 | Lightning Attunement | [已核](https://poe2db.tw/tw/Lightning_Attunement) |
| 恢復 I | Second Wind I | [已核](https://poe2db.tw/tw/Second_Wind_I) |
| 致命毒藥 I | Deadly Poison I | [已核](https://poe2db.tw/tw/Deadly_Poison_I) |
| 野性殘暴 I | Brutality I | [已核](https://poe2db.tw/tw/Brutality_I) |
| 野性殘暴 II | Brutality II | [已核](https://poe2db.tw/tw/Brutality_II) |
| 集中範圍 | Concentrated Area | [已核](https://poe2db.tw/tw/Concentrated_Area) |
| 元素武裝 I | Elemental Armament I | [已核](https://poe2db.tw/tw/Elemental_Armament_I) |
| 增幅光環 I | Magnified Area I | [已核](https://poe2db.tw/tw/Magnified_Area_I) |
| 隱藏 | Conceal | [已核](https://poe2db.tw/tw/Conceal) |
| 亢奮 | Innervate | [已核](https://poe2db.tw/tw/Innervate) |
| 審慎 | Deliberation | [已核](https://poe2db.tw/tw/Deliberation) |

### 显著天赋与昇華节点对照

| 繁中名称 | 英文原名 | 核验入口 |
| :--- | :--- | :--- |
| 靈巧雙手 | Nimble Hands | [已核](https://poe2db.tw/tw/Nimble_Hands) |
| 弱點 | Weak Points | [已核](https://poe2db.tw/tw/Weak_Points) |
| 連續攻擊 | Concussive Attack | [已核](https://poe2db.tw/tw/Concussive_Attack) |
| 來自暗影 | From the Shadows | [已核](https://poe2db.tw/tw/From_the_Shadows) |
| 無盡苦痛 | Lasting Anguish | [已核](https://poe2db.tw/tw/Lasting_Anguish) |
| 洞察麻煩 | Eye for Trouble | [已核](https://poe2db.tw/tw/Eye_for_Trouble) |
| 潰爛傷口 | Festering Wounds | [已核](https://poe2db.tw/tw/Festering_Wounds) |
| 組織切除 | Necrosectomy | [已核](https://poe2db.tw/tw/Necrosectomy) |
| 黑暗之債 | A Debt to Darkness | [已核](https://poe2db.tw/tw/A_Debt_to_Darkness) |
| 拷問者的快感 | Torturer's Thrill | [已核](https://poe2db.tw/tw/Torturer's_Thrill) |
| 活體解剖 | Vivisection | [已核](https://poe2db.tw/tw/Vivisection) |
| 致盲打擊 | Blinding Strike | [已核](https://poe2db.tw/tw/Blinding_Strike) |
| 致殘毒素 | Crippling Toxins | [已核](https://poe2db.tw/tw/Crippling_Toxins) |
| 低容忍 | Low Tolerance | [已核](https://poe2db.tw/tw/Low_Tolerance) |
| 灌注之刃 | Infused Edge | [已核](https://poe2db.tw/tw/Infused_Edge) |
| 手裏劍 | Shuriken | [已核](https://poe2db.tw/tw/Shuriken_) |
| 砥礪之刃 | Honed Blade | [已核](https://poe2db.tw/tw/Honed_Blade) |
| 風格轉換 | Stylebender | [已核](https://poe2db.tw/tw/Stylebender) |
| 撼敵之掌 | Staggering Palm | [已核](https://poe2db.tw/tw/Staggering_Palm) |
| 遞增毒素 | Escalating Toxins | [已核](https://poe2db.tw/tw/Escalating_Toxins) |
| 蓄積毒素 | Building Toxins | [已核](https://poe2db.tw/tw/Building_Toxins) |
| 影行 | Shadewalk | [已核](https://poe2db.tw/tw/Shadewalk) |
| 正念覺察 | Mindful Awareness | [已核](https://poe2db.tw/tw/Mindful_Awareness) |
| 殺手本能 | Killer Instinct | [已核](https://poe2db.tw/tw/Killer_Instinct) |
| 審慎計畫 | Careful Planning | [已核](https://poe2db.tw/tw/Careful_Planning) |
| 風箏高手 | Kite Runner | [已核](https://poe2db.tw/tw/Kite_Runner) |
| 物質固化 | Material Solidification | [已核](https://poe2db.tw/tw/Material_Solidification) |
| 偷取毒素 | Leeching Toxins | [已核](https://poe2db.tw/tw/Leeching_Toxins) |
| 普洛斯彼羅之刃 | Prospero's Blade | [已核](https://poe2db.tw/tw/Prospero's_Blade) |
| 死神之觸 | Reaper's Touch | [已核](https://poe2db.tw/tw/Reaper's_Touch) |
| 魂魄蒐集者 | Soul Collector | [已核](https://poe2db.tw/tw/Soul_Collector) |
| 靈巧幽影 | Elusive Shade | [已核](https://poe2db.tw/tw/Elusive_Shade) |
| 目標：馬雷葛蘿的工作坊 | Maligaro's Workshop | [已核](https://poe2db.tw/tw/Target%3A_Maligaros_Workshop) |
| 馬雷葛蘿的完美 | Maligaro's Perfection | [已核](https://poe2db.tw/tw/Maligaro's_Perfection) |

### 职业、底材、药剂与物品对照

| 繁中名称 | 英文原名 | 核验入口 |
| :--- | :--- | :--- |
| 刺客 | Assassin | [已核](https://poe2db.tw/tw/Assassin) |
| 潛伏者 | Infiltrator | [已核](https://poe2db.tw/tw/Infiltrator) |
| 玻璃利片 | Glass Shank | [已核](https://poe2db.tw/tw/Glass_Shank) |
| 巫婆小刀 | Crone Knife | [已核](https://poe2db.tw/tw/Crone_Knife) |
| 簡易匕首 | Simple Dagger | [已核](https://poe2db.tw/tw/Simple_Dagger) |
| 剝皮刀 | Skinning Knife | [已核](https://poe2db.tw/tw/Skinning_Knife) |
| 黑曜石匕首 | Obsidian Dagger | [已核](https://poe2db.tw/tw/Obsidian_Dagger) |
| 粗糙脛甲 | Rough Greaves | [已核](https://poe2db.tw/tw/Rough_Greaves) |
| 鏽蝕巨盔 | Rusted Greathelm | [已核](https://poe2db.tw/tw/Rusted_Greathelm) |
| 生皮腰帶 | Rawhide Belt | [已核](https://poe2db.tw/tw/Rawhide_Belt) |
| 結實長手套 | Stocky Mitts | [已核](https://poe2db.tw/tw/Stocky_Mitts) |
| 修士裝束 | Marabout Garb | [已核](https://poe2db.tw/tw/Marabout_Garb) |
| 風帽之面 | Hooded Mask | [已核](https://poe2db.tw/tw/Hooded_Mask) |
| 縫紉輕鞋 | Threaded Shoes | [已核](https://poe2db.tw/tw/Threaded_Shoes) |
| 麻布裹手 | Linen Wraps | [已核](https://poe2db.tw/tw/Linen_Wraps) |
| 紅玉戒指 | Ruby Ring | [已核](https://poe2db.tw/tw/Ruby_Ring) |
| 黃玉戒指 | Topaz Ring | [已核](https://poe2db.tw/tw/Topaz_Ring) |
| 琥珀護身符 | Amber Amulet | [已核](https://poe2db.tw/tw/Amber_Amulet) |
| 編籠陷阱 | Basket Trap | [已核](https://poe2db.tw/tw/Basket_Trap) |
| 鍛鐵戒指 | Iron Ring | [已核](https://poe2db.tw/tw/Iron_Ring) |
| 良質生命藥劑 | Greater Life Flask | [已核](https://poe2db.tw/tw/Greater_Life_Flask) |
| 良質魔力藥劑 | Greater Mana Flask | [已核](https://poe2db.tw/tw/Greater_Mana_Flask) |
| 巨大生命藥劑 | Gargantuan Life Flask | [已核](https://poe2db.tw/tw/Gargantuan_Life_Flask) |
| 巨大魔力藥劑 | Gargantuan Mana Flask | [已核](https://poe2db.tw/tw/Gargantuan_Mana_Flask) |
| 藍玉護符 | Sapphire Charm | [已核](https://poe2db.tw/tw/Sapphire_Charm) |
| 解凍護符 | Thawing Charm | [已核](https://poe2db.tw/tw/Thawing_Charm) |
| 低階工匠石 | Lesser Jeweller's Orb | [已核](https://poe2db.tw/tw/Lesser_Jeweller's_Orb) |
| Balbala | Balbala | 待核；保留作者英文 |
| Barya | Barya | 待核；保留作者英文 |
| 驚恐 | Haunted | [已核](https://poe2db.tw/tw/Haunted) |

### 区域、人物与剧情目标对照

| 繁中名称 | 英文原名 | 核验入口 |
| :--- | :--- | :--- |
| 倫利 | Renly | [已核](https://poe2db.tw/tw/Act_1) |
| 皆伐 | Clearfell | [已核](https://poe2db.tw/tw/Clearfell) |
| 吞噬獸 | Devourer | [已核](https://poe2db.tw/tw/Act_1) |
| 荊棘懼怪 | Brambleghast | [已核](https://poe2db.tw/tw/Act_1) |
| 鐵鏽之王 | The Rust King | [已核](https://poe2db.tw/tw/The_Rust_King) |
| 纏縛陰林 | The Grim Tangle | [已核](https://poe2db.tw/tw/The_Grim_Tangle) |
| 無盡悲歌的拉克朗 | Lachlann | [已核](https://poe2db.tw/tw/Act_1) |
| 奧格姆農地 | Ogham Farmlands | [已核](https://poe2db.tw/tw/Ogham_Farmlands) |
| 泥沼陋居 | Mud Burrow | [已核](https://poe2db.tw/tw/Mud_Burrow) |
| 葛瑞爾林 | The Grelwood | [已核](https://poe2db.tw/tw/The_Grelwood) |
| 忘卻女巫．阿瑞涅 | Areagne | [已核](https://poe2db.tw/tw/Act_1) |
| 配偶的墓室 | Tomb of the Consort | [已核](https://poe2db.tw/tw/Tomb_of_the_Consort) |
| 政務官陵墓 | Mausoleum of the Praetor | [已核](https://poe2db.tw/tw/Mausoleum_of_the_Praetor) |
| 獵場 | Hunting Grounds | [已核](https://poe2db.tw/tw/Hunting_Grounds) |
| 劊子手 | The Executioner | [已核](https://poe2db.tw/tw/The_Executioner) |
| 奧格姆村 | Ogham Village | [已核](https://poe2db.tw/tw/Ogham_Village) |
| 奧格姆宅第 | Ogham Manor | [已核](https://poe2db.tw/tw/Ogham_Manor) |
| 宅第壁壘 | Manor Ramparts | [已核](https://poe2db.tw/tw/Act_1) |
| 蕾堤絲 | Leitis | [已核](https://poe2db.tw/tw/Act_1) |
| 札卡 | Zarka | [已核](https://poe2db.tw/tw/Act_2) |
| 瓦斯提里郊區 | Vastiri Outskirts | [已核](https://poe2db.tw/tw/Vastiri_Outskirts) |
| 乳齒象惡地 | Mastodon Badlands | [已核](https://poe2db.tw/tw/Mastodon_Badlands) |
| 掩埋神殿 | Buried Shrines | [已核](https://poe2db.tw/tw/Buried_Shrines) |
| 泰坦石窟 | Titan Grotto | [已核](https://poe2db.tw/tw/Act_2) |
| 金氏島 | Isle of Kin | [已核](https://poe2db.tw/tw/Isle_of_Kin) |
| 劇毒墓穴 | Venom Crypts | [已核](https://poe2db.tw/tw/Act_3) |
| 風沙沼澤 | Sandswept Marsh | [已核](https://poe2db.tw/tw/Sandswept_Marsh) |
| 阿札克泥沼 | The Azak Bog | [已核](https://poe2db.tw/tw/The_Azak_Bog) |
| 泰坦之谷 | Valley of the Titans | [已核](https://poe2db.tw/tw/Valley_of_the_Titans) |
| 瓦卡帕努島 | Whakapanu Island | [已核](https://poe2db.tw/tw/Whakapanu_Island) |
| 亡者之殿 | Halls of the Dead | [已核](https://poe2db.tw/tw/Halls_of_the_Dead) |
| 塔赫亞的考驗 | Tawhoa | [已核](https://poe2db.tw/tw/Act_4) |
| 塔薩里奧的考驗 | Tasalio | [已核](https://poe2db.tw/tw/Act_4) |
| 拿馬乎的考驗 | Ngamahu | [已核](https://poe2db.tw/tw/Act_4) |
| 廢棄監獄 | Abandoned Prison | [已核](https://poe2db.tw/tw/Abandoned_Prison) |
| 部落藥術 | Tribal Medicine | [已核](https://poe2db.tw/tw/Tribal_Medicine) |
| Qimah | Qimah | 待核；保留作者英文 |
| Tabana | Tabana | 待核；保留作者英文 |
| 鴉鈴 | Crowbell | [已核](https://poe2db.tw/tw/Act_1) |
| 烏娜 | Una | [已核](https://poe2db.tw/tw/Una) |
| 凱斯城 | Keth | [已核](https://poe2db.tw/tw/Keth) |
| 蟒蛇女王．卡巴拉 | Kabala | [已核](https://poe2db.tw/tw/Act_2) |
| 戴斯哈 | Deshar | [已核](https://poe2db.tw/tw/Deshar) |
| 叢林遺跡 | Jungle Ruins | [已核](https://poe2db.tw/tw/Jungle_Ruins) |
| 神威銀拳 | Mighty Silverfist | [已核](https://poe2db.tw/tw/Mighty_Silverfist) |
| 阿戈拉 | Aggorat | [已核](https://poe2db.tw/tw/Aggorat) |
| 旅程之末 | Journey's End | [已核](https://poe2db.tw/tw/Journey's_End) |
| 哈特林統帥 | Captain Hartlin | [已核](https://poe2db.tw/tw/Captain_Hartlin) |
| 白之亞瑪 | Yama the White | [已核](https://poe2db.tw/tw/Act_4) |
| 逸樂之窟 | Den of Pleasure | [已核](https://poe2db.tw/tw/Den_of_Pleasure) |
| Theater of Flesh | Theater of Flesh | 待核；保留作者英文 |
| 衛士角鬥場 | Grand Arena | [已核](https://poe2db.tw/tw/Act_5) |
| 特拉特斯獨眼巨人．薩克斯 | Thrax | [已核](https://poe2db.tw/tw/Act_5) |
| 歐莉雅娜之夢 | Oriana's Dream | [已核](https://poe2db.tw/tw/Oriana's_Dream) |
| Church of the Fractured | Church of the Fractured | 待核；保留作者英文 |
| Wolvenhold | Wolvenhold | 待核；保留作者英文 |
| Oswin | Oswin | 待核；保留作者英文 |
| Khari Crossing | Khari Crossing | 待核；保留作者英文 |
| Akthi | Akthi | 待核；保留作者英文 |
| Anundr | Anundr | 待核；保留作者英文 |
| Howling Caves | Howling Caves | 待核；保留作者英文 |
| Abominable Yeti | Abominable Yeti | 待核；保留作者英文 |
| 腐敗獸群．貝伊拉 | Beira of the Rotten Pack | [已核](https://poe2db.tw/tw/Beira_of_the_Rotten_Pack) |
| 弗雷索恩 | Freythorn | [已核](https://poe2db.tw/tw/Freythorn) |
| 迷霧之王 | The King in the Mists | [已核](https://poe2db.tw/tw/The_King_in_the_Mists) |
| 存活儀式．燭光 | Candlemass | [已核](https://poe2db.tw/tw/Act_1) |
| 戴斯哈尖塔 | Spires of Deshar | [已核](https://poe2db.tw/tw/Act_2) |
| 卡洛翰的姐妹 | Sisters of Garukhan | [已核](https://poe2db.tw/tw/Sisters_of_Garukhan) |
| 吉卡尼的機械迷城 | Jiquani's Machinarium | [已核](https://poe2db.tw/tw/Jiquani's_Machinarium) |
| 遺忘的黑顎 | Blackjaw | [已核](https://poe2db.tw/tw/Act_3) |
| 沼澤女巫．尹娜杜克 | Ignagduk | [已核](https://poe2db.tw/tw/Act_3) |
| 熔岩寶庫 | The Molten Vault | [已核](https://poe2db.tw/tw/The_Molten_Vault) |
| 悉妮蔻拉之眼 | Eye of Hinekora | [已核](https://poe2db.tw/tw/Eye_of_Hinekora) |
| Navali's Rest | Navali's Rest | 待核；保留作者英文 |
| 凋落陵墓 | Blighted Crypt | [已核](https://poe2db.tw/tw/Blighted_Crypt) |
| Source of the Blight | Source of the Blight | 待核；保留作者英文 |
| Kriar Village | Kriar Village | 待核；保留作者英文 |
| 迷失長矛．萊塔拉 | Lythara | [已核](https://poe2db.tw/tw/Act_3) |
