# Fubgun《流放之路 2》1.0 暗影终局陷阱攻略

> [!IMPORTANT]
> - **同步日期 / 原帖更新**：2026-12-14 · [Mobalytics 原帖](https://mobalytics.gg/poe-2/builds/fubgun-shadow-endgame-build-guide) · [Fubgun 实战视频](https://www.youtube.com/watch?v=3z3VySzHt-U)
> - **参考角色**：FubgunShadow（93 级 **潛伏者** / Infiltrator）。
> - **转型门槛**：剧情通关、拿到 6 点昇華并点出 **目標：馬雷葛蘿的工作坊**（Target: Maligaro's Workshop）。此前用[陷阱开荒篇](index.html)的 **震盪陷阱**（Concussive Trap）＋ **冰凍陷阱**（Freezing Trap），保留原有开荒装备直到转型条件齐全。

## 一、从碎冰转到靈體穿刺

**目標：帝王試煉迷宮**（Target: The Lord's Labyrinth）让危害引爆时触发 **飛鏢陷阱**（Dart Traps）。**目標：馬雷葛蘿的工作坊** 将施加的 **穿刺**（Impale）转为 **靈體穿刺**（Spectral Impale），引出穿刺的混沌范围伤害会施加 **神經毒素**（Neurotoxin）。用 **彈片陷阱**（Shrapnel Trap）铺场，接 **虛無陷阱**（Null Trap）扫怪；打 Boss 时把充能集中给 **群集陷阱**（Cluster Trap）。

> [!CAUTION]
> **飛鏢陷阱** 必须吃到任意来源的 **附加閃電點傷** 才能触发 **活躍閃電 II**（Living Lightning II）。可用带攻击闪电点伤的戒指、在陷阱武器插一颗闪电符文，或把 **閃電同調**（Lightning Attunement）连到 **飛鏢陷阱**。后者是补点伤的备选，原帖五连见技能表。

**欺詐面具**（Subterfuge Mask）按头盔的装备能量护盾（ES）增加闪避，头盔以 400+ ES 为提升目标。**光譜守護**（Spectral Ward）按胸甲的装备闪避增加最大 ES，优先高纯闪或高数值闪避／护盾胸甲。两者叠加 **鬼魂之舞**（Ghost Dance）与 **風魔舞者**（Wind Dancer），让闪避、护盾上限和护盾恢复配合起来。

```mermaid
flowchart LR
    A["震盪／冰凍开荒"] --> B["工作坊转型"] --> C["彈片 → 虛無刷图"] --> D["群集陷阱打王"]
```

## 二、装备优先级与制作

表中顺序沿用原帖。已有能用的开荒陷阱武器时，先把盾头、切组匕首和戒指补齐。做最终陷阱武器时另按 **% 物理伤害 → 物理点伤 → 所有陷阱技能等级 → 暴击** 排优先级。商人刷到高 % 物伤底子就买下来，集中投入品质、孔位和符文；防具用抗性符文补缺口，陷阱武器优先 **鍛鐵符文**（Iron Rune）。

| 顺序 | 部位与底材 | 重点词缀与符文 |
| :--- | :--- | :--- |
| 1 | 头盔 · **巫術頭冠**（Sorcerous Tiara） | 样装 379 ES，追 400+ ES。优先固定及百分比 ES，再找火抗、智慧；样装用火抗符文。 |
| 2 | 组 2 主手 · **鎖甲破壞者**（Mail Breaker） | 隐含伏击击中破 400–500 护甲；找命中、攻速、击杀回生命、物理伤害偷取生命。 |
| 3 | 组 2 副手 · **巫婆小刀**（Crone Knife） | 附加闪电点伤、攻速。检查 **飛鏢陷阱** 触发时实际可用的闪电来源。 |
| 4 | 左戒 · **紅玉戒指**（Ruby Ring） | 攻击物理点伤、生命、命中、敏捷、稀有度、闪电抗性。 |
| 5 | 右戒 · **紅玉戒指**（Ruby Ring） | 原帖攻击闪电点伤参考 1–28 至 1–32，用于 **活躍閃電 II**；另找攻击物理点伤、% 混沌伤害和三元素抗性。 |
| 6 | 项链 · **恆星項鍊**（Stellar Amulet） | 隐含全属性；优先所有陷阱技能等级 +2、% ES，再找稀有度、暴击伤害加成、敏捷。 |
| 7 | 胸甲 · **訓鷹者外衣**（Falconer's Jacket） | 样装 1388 闪避／427 ES，追高阶固定及百分比闪避／ES，再补敏捷、闪电抗性。样装用两颗 14% 护甲／闪避／ES 符文和一颗 5% 移速符文。 |
| 8 | 手套 · **追隨者腕帶**（Adherent Cuffs） | 攻击物理点伤、生命、攻速、抗性；样装用冰抗符文。 |
| 9 | 腰带 · **華麗腰帶**（Ornate Belt） | 隐含减少护符充能消耗，1–3 个护符栏位；找生命、力量和抗性。 |
| 10 | 鞋 · **速行輕鞋**（Quickslip Shoes） | 优先 25%+ 移速，补生命、魔力、抗性、生命回复；样装用冰抗符文。 |
| 11 | 组 1 主手 · **傑作陷阱**（Masterwork Trap） | 需求 78 级、100 智慧、86 敏捷；陷阱上限 +1。参考 135–154% 物伤、附加 (16–24) 至 (28–42) 物伤、所有陷阱技能等级 +4、17–19% 攻速。用 **鍛鐵符文**，缺闪电点伤时腾一孔给闪电符文。 |

### 药剂与三护符

| 物品 | 选择 |
| :--- | :--- |
| **終極生命藥劑**（Ultimate Life Flask） | 28–30% 恢复立即生效，搭配击杀获得充能。 |
| **終極魔力藥劑**（Ultimate Mana Flask） | 提高恢复量与最大充能。 |
| **解凍護符**（Thawing Charm） | 冻结时触发；找恢复生命与最大充能。 |
| **斧頭之隕**（The Fall of the Axe） | 传奇 **白銀護符**（Silver Charm），受缓速影响时触发，效果期间获得 **猛攻**（Onslaught）。 |
| **滅火護符**（Dousing Charm） | 点燃时触发；优先最大充能。 |

原帖天赋留了 2 个珠宝插槽，示例配置未插珠宝。

## 三、技能、辅助顺序与实战循环

**辅助容量**为 **力量 50 ｜ 敏捷 60 ｜ 智慧 40**。**精魂预算 90**，由 **鬼魂之舞** 30、**風魔舞者** 30、**拾荒者護板**（Scrap Collector）30 组成。表中的圈号是跨技能的全局升级顺序，数字越小越先补。

| 技能（繁中 / 英文） | 武器组与用途 | 辅助连法与全局优先级 |
| :--- | :--- | :--- |
| **彈片陷阱**（Shrapnel Trap） | 武器组 1 · 清图 | **野性殘暴 II**（Brutality II）`④` + **分量**（Heft）`⑤` + **範圍擴大 II**（Magnified Area II）`⑥` + **重新佈署 II**（Rearm II）`⑦` + **遠程射擊 II**（Longshot II）`㉗` |
| **群集陷阱**（Cluster Trap） | 武器组 1 · Boss | **野性殘暴 II**（Brutality II）`⑫` + **重新佈署 II**（Rearm II）`⑬` + **集中範圍**（Concentrated Area）`⑭` + **分量**（Heft）`⑮` + **近身戰 II**（Close Combat II）`⑯` |
| **虛無陷阱**（Null Trap） | 武器组 1 · 清图 | **混沌同調**（Chaos Attunement）`⑳` + **範圍擴大 II**（Magnified Area II）`㉑` + **重新佈署 II**（Rearm II）`㉒` + **野性殘暴 II**（Brutality II）`㉓` |
| **鬼魂之舞**（Ghost Dance） | 常驻 · 17 级 · 精魂 30 | **冷卻時間恢復 I**（Cooldown Recovery I）`②` |
| **風魔舞者**（Wind Dancer） | 常驻 · 12 级 · 精魂 30 | **擊退**（Knockback）`③` |
| **飛鏢陷阱**（Dart Traps） | 二升赋予 · 自动触发 | **活躍閃電 II**（Living Lightning II）`⑧` + **彈射 II**（Ricochet II）`⑨` + **割除**（Excision）`⑩` + **連鎖 III**（Chain III）`⑪` + **多重射擊 II**（Multishot II）`㉖` |
| **拾荒者護板**（Scrap Collector） | 常驻 · 精魂 30 | **和諧殘跡 II**（Harmonic Remnants II）`⑰` + **豐沛痕跡 II**（Abundant Remnants II）`⑱` |
| **暗影斗篷**（Shroud） | 武器组 2 · 位移 | **疾速攻擊 II**（Rapid Attacks II）`㉚` + **盛怒 III**（Rage III）`⑲` |
| **絕望**（Despair） | **武器组 2** · 18 级 | **效率 II**（Efficiency II）`①` + **延長持續時間 II**（Prolonged Duration II）`㉘` + **強效詛咒**（Heightened Curse）`㉙` |
| **應急計畫**（Contingency Plan） | Boss 爆发 | **延長持續時間 II**（Prolonged Duration II）`㉔` + **冷卻時間恢復 II**（Cooldown Recovery II）`㉕` |

### 刷图与 Boss

- **刷图**：丢 **1× 彈片陷阱**，再丢 **1× 虛無陷阱**。一般怪群先按这两步走，留充能给下一群。
- **Boss**：切武器组 2 挂 **絕望**（Despair）→ 开 **應急計畫**（Contingency Plan）→ 回武器组 1 连发 **群集陷阱**／**彈片陷阱**。把 **拾荒者護板** 的残片全喂给 **群集陷阱**，有残片时先用掉它的充能再拾取。

## 四、潛伏者 8/8 昇華与天赋树

### 昇華顺序

1. **專業規劃**（Expert Planning），非立即生效的冷却技能使用次数 +1，冷却恢复速度提高 30%。
2. **目標：帝王試煉迷宮**（Target: The Lord's Labyrinth），获得 **飛鏢陷阱**，由自身危害引爆触发。
3. **目標：馬雷葛蘿的工作坊**（Target: Maligaro's Workshop），施加的穿刺变为 **靈體穿刺**，引出穿刺的混沌范围伤害施加 **神經毒素**。这是转型必点。
4. **宏偉劫盜**（The Grand Heist），提供 **伊澤洛的原型**（Izaro's Prototype）／**卡迪根的巨作**（Cadigan's Masterwork）二选一。原帖另提到 **馬雷葛蘿的完美**（Maligaro's Perfection），此处按规划器点法记录第四升。

规划器快照显示主干超出标示上限 9 点（约 132/123），武器组 1 为 24/24，组 2 为 17/24。按角色可用点数先保证主干机制与组 1 输出，再补组 2 的机动、防御和珠宝槽。

![终局陷阱天赋树 · 主干与双武器组](images/endgame/tree_01_endgame.png)

### 主干 · 19 个显著天赋

1. **靈巧雙手**（Nimble Hands），敏捷与智慧各 +5，技能速度提高 8%。
2. **正念覺察**（Mindful Awareness），闪避与能量护盾各提高 24%。
3. **影行**（Shadewalk），敏捷与智慧各 +5，魔力回复率提高 15%，移速提高 4%。
4. **弱點**（Weak Points），伤害型异常持续时间提高 10%；过去 8 秒施加过伤害型异常时，伤害提高 16%；过去 8 秒引出过穿刺时，伤害提高 16%。
5. **欺詐面具**（Subterfuge Mask），头盔每 1 点装备能量护盾提供 1 点闪避。
6. **敏捷演替**（Agile Succession），攻速提高 6%；近期击中过敌人时，闪避提高 30%。
7. **無盡苦痛**（Lasting Anguish），有 25% 超越几率额外引出一层穿刺；过去 8 秒每引出一层穿刺，使目标生命回复率降低 20%。
8. **撼敵之掌**（Staggering Palm），物理伤害、击退距离和目眩（Daze）幅度各提高 25%。
9. **工程謎團**（Engineering Enigma），投掷陷阱的技能冷却使用次数 +1。
10. **專業工兵**（Specialty Sapper），危害有 10% 超越几率重新武装；由危害施加的触电或冻结可多消耗 1 次。
11. **催化觸發**（Catalytic Trigger），击杀敌人时，敌人身上每种异常状态提供 10% 几率恢复一次陷阱冷却使用次数。
12. **風格轉換**（Stylebender），物理伤害提高 25%，力量 +10；击中带异常的目标时，破甲量提高 30%。
13. **破壞裝置**（Devastating Devices），破除潜行时触发的第 1／2／3 个陷阱分别获得 10%／20%／40% 重新武装超越几率。
14. **巧妙構築**（Clever Construction），所有陷阱技能等级 +1，陷阱上限 +1。
15. **活體解剖**（Vivisection），目标可承受的最大穿刺层数 +5。
16. **凋落尖刺**（Blighted Barbs），目标每有一层穿刺，诅咒幅度提高 2%，最多 20%。
17. **拷問者的快感**（Torturer's Thrill），过去 8 秒每引出一层穿刺，穿刺幅度提高 4%，最多 40%。
18. **光譜守護**（Spectral Ward），胸甲每 12 点装备闪避提供 1 点最大能量护盾。
19. **審慎計畫**（Careful Planning），技能速度提高 5%，冷却恢复速度提高 15%。

### 武器组 1 · 8 个输出天赋

20. **眩旋橫掃**（Dizzying Sweep），攻击范围伤害提高 20%，攻击范围提高 10%。
21. **致盲打擊**（Blinding Strike），攻击伤害提高 20%，致盲效果和晕眩累积各提高 10%。
22. **十重打擊**（Tenfold Attacks），力量 +10，攻速提高 4%；近期击中过敌人时，攻速再提高 6%。
23. **恐懼癱瘓**（Paralysed in Fear），定身累积和致盲持续时间各提高 20%，使敌人定身时同时威吓 4 秒。
24. **連續攻擊**（Concussive Attack），攻击伤害提高 25%，晕眩累积提高 15%。
25. **狂亂延伸**（Frantic Reach），攻击范围提高 15%，命中值降低 20%。
26. **吸收之力**（Imbibed Power），过去 8 秒用过药剂时攻速提高 6%；过去 8 秒用过生命药剂时伤害提高 25%。
27. **殺手本能**（Killer Instinct），满血时攻击伤害提高 40%，低血时提高 60%。

### 武器组 2 · 6 个机动与防御天赋

28. **逃逸速度**（Escape Velocity），闪避提高 30%，移速提高 3%。
29. **靈貓狡捷**（Catlike Agility），闪避提高 25%；近期翻滚时闪避再提高 40%；使用技能时的移速惩罚降低 3%。
30. **模糊**（Blur），敏捷 +10，闪避提高 20%，移速提高 4%。
31. **來自暗影**（From the Shadows），伏击技能伤害提高 30%；近期破除潜行时闪避提高 30%，潜行时移速提高 6%。
32. **閃閃發光**（Shimmering），能量护盾充能开始速度加快 10%；近期未被击中时闪避提高 20%，拥有能量护盾时移速提高 3%。
33. **無形**（Immaterial），拥有能量护盾时闪避提高 30%；过去 2 秒内开始过能量护盾充能时，闪避提高 50%。

## 五、剧情永久奖励

沿用开荒篇同版本的剧情奖励。第五、六章与间章分别列出，按角色任务记录补漏。标注「繁中待核」的任务保留原文。

### 可选奖励

| 章节 | 地图 / 任务（繁中 / 英文） | Fubgun 推荐选择（繁中 / 效果） |
| :--- | :--- | :--- |
| **第二章** | **泰坦之谷**（Valley of the Titans）— 聖物祭壇 | **護符充能獲取提高 30%** / **+1 護符欄位** |
| **第三章** | **劇毒墓穴**（The Venom Crypts）— 屍蛇毒液 | **暈眩門檻提高 25%** |
| **第四章** | **瓦卡帕努島**（Whakapanu Island）— 大白鯊 | **全域護甲、閃避與能量護盾提高 30%** |
| **第四章** | **亡者之殿**（Halls of the Dead）— 塔赫亞試煉 | **+5% 閃電抗性** |
| **第四章** | **亡者之殿**（Halls of the Dead）— 塔薩里奧試煉 | **+5% 冰冷抗性** |
| **第四章** | **亡者之殿**（Halls of the Dead）— 納瑪乎試煉 | **+5% 火焰抗性** |
| **第四章** | **亡者之殿**（Halls of the Dead）— 部落秘藥 | **全域護甲、閃避與能量護盾提高 30%** |
| **第四章** | **棄置監獄**（Abandoned Prison）— 正義女神 | **藥劑的生命恢復效果提高 30%** |
| **間章** | **奇瑪**（Qimah）— 塔巴納之柱 | **冷卻回復率提高 12%** |

### 额外武器组天赋点

| 章节 | 地图与目标（繁中 / 英文） | 奖励 |
| :--- | :--- | :--- |
| **第一章** | **獵場**（Hunting Grounds）— 击杀 **鴉鈴**（The Crowbell） | +2 武器组天赋点 |
| **第一章** | **奧格姆農地**（Ogham Farmlands）— 拾取 **魯特琴** 后交给 **烏娜**（Una's Hut） | +2 武器组天赋点 |
| **第二章** | **凱斯城**（Keth）— 击杀 **卡巴拉**（Kabala, Constrictor Queen） | +2 武器组天赋点 |
| **第二章** | **戴斯哈**（Deshar）— 拾取 **遺書**（Final Letter）回城交付 | +2 武器组天赋点 |
| **第三章** | **叢林遺跡**（Jungle Ruins）— 击杀 **神威銀拳**（Mighty Silverfist） | +2 武器组天赋点 |
| **第三章** | **阿戈拉**（Aggorat）— 献祭 **犧牲之心**（Blood Sacrifice） | +2 武器组天赋点 |
| **第四章** | **旅程之末**（Journey's End）— 击杀 **哈特林統帥**（Captain Hartlin） | +2 武器组天赋点，另有 13 级技能宝石与 **譫妄**（Delirium）掉落 |
| **第四章** | **亡者之殿**（Halls of the Dead）— 击杀 **白之亞瑪**（Yama The White） | +2 武器组天赋点 |
| **第五章** | **逸樂之窟**（Den of Pleasure）— Theater of Flesh〔繁中待核〕 | +2 武器组天赋点 |
| **第五章** | **衛士角鬥場**（The Grand Arena）— **特拉特斯獨眼巨人．薩克斯**（Thrax, Cyclops of Trarthus） | +2 武器组天赋点 |
| **第六章** | **歐莉雅娜之夢**（Oriana's Dream）— Church of the Fractured〔繁中待核〕 | +2 武器组天赋点 |

下表保留仓库原有间章清单。按当前角色的任务记录补漏，第五、六章与间章的条目请分别核对。

| 章节 | 地图与目标（繁中 / 英文） | 奖励 |
| :--- | :--- | :--- |
| **間章** | **狼堡**（Wolvenhold）— 击杀 **歐斯溫**（Oswin, the Dread Warden） | +2 武器组天赋点 |
| **間章** | **卡里交匯道**（The Khari Crossing）— 击杀 **艾克提與艾能德**（Akthi and Anundr） | +2 武器组天赋点 |
| **間章** | **狂嗥洞穴**（Howling Caves）— 击杀 **怪異雪獸**（The Abominable Yeti） | +2 武器组天赋点 |

### 抗性、精魂、生命与功能解锁

| 章节 | 地图与目标（繁中 / 英文） | 永久奖励 |
| :--- | :--- | :--- |
| **第一章** | **皆伐**（Clearfell）— **貝伊拉**（Beira of the Rotten Pack） | **+10% 冰冷抗性** |
| **第一章** | **弗雷索恩**（Freythorn）— **迷霧之王**（The King in the Mists） | **+30 精魂**（Spirit） |
| **第一章** | **奧格姆宅第**（Ogham Manor）— **活體儀式．坎德爾馬斯**（Candlemass） | **+20 最大生命** |
| **第二章** | **戴斯哈尖塔**（The Spires of Deshar）— **卡洛翰的姊妹**（Sisters of Garukhan） | **+10% 閃電抗性** |
| **第三章** | **吉卡尼的機械迷城**（Jiquani's Machinarium）— **黑顎**（Blackjaw, the Remnant） | **+10% 火焰抗性** |
| **第三章** | **阿札克泥沼**（The Azak Bog）— **沼澤女巫．伊格納杜克**（Ignagduk） | **+30 精魂**（Spirit） |
| **第三章** | **熔火寶庫**（The Molten Vault）— 通关解锁 | 解锁 **重鑄台**（Reforging Bench） |
| **第四章** | **悉妮蔻拉之眼**（Eye of Hinekora）— 納瓦莉安息處（Navali's Rest） | **最大魔力提高 5%** |
| **間章** | **卡里交匯道**（The Khari Crossing）— 熔火神殿（Molten Shrine） | **最大生命提高 5%** |
| **間章** | **克里亞村**（Kriar Village）— **萊塔拉**（Lythara, the Wayward Spear） | **+40 精魂**（Spirit） |

## 六、繁中／英文术语速查

| 类别 | 繁中名称 | 英文原名 |
| :--- | :--- | :--- |
| 核心机制 | 靈體穿刺／神經毒素 | Spectral Impale / Neurotoxin |
| 刷图与单体 | 彈片陷阱／虛無陷阱／群集陷阱 | Shrapnel Trap / Null Trap / Cluster Trap |
| 雷电触发 | 飛鏢陷阱／活躍閃電 II／閃電同調 | Dart Traps / Living Lightning II / Lightning Attunement |
| 双防体系 | 欺詐面具／光譜守護／鬼魂之舞／風魔舞者 | Subterfuge Mask / Spectral Ward / Ghost Dance / Wind Dancer |
| Boss 技能 | 絕望／應急計畫／拾荒者護板 | Despair / Contingency Plan / Scrap Collector |
| 毕业武器 | 傑作陷阱／鍛鐵符文 | Masterwork Trap / Iron Rune |
| 传奇护符 | 斧頭之隕（白銀護符） | The Fall of the Axe (Silver Charm) |
