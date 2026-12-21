# Fubgun《流放之路 2》1.0 暗影毒氣箭矢五阶攻略

> [!IMPORTANT]
> - **原帖更新** 2026-12-20 · **同步日期** 2026-12-21 · 1.0 CoW · [Mobalytics 原帖](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow) · [Fubgun 实战视频](https://www.youtube.com/watch?v=zhEqJPoNNBs)
> - **参考角色** FubgunShadow（98 级 **潛伏者** / Infiltrator）。
> - 剧情阶段可走[陷阱开荒](index.html)。约 50 级能装备 **希望之火**（The Flame of Hope）时即可转弓，Starter 截图使用 76 级天赋树。

## 一、五阶路线总览

```mermaid
flowchart LR
    A["Starter 起步"] --> B["Midgame 中期"] --> C["Endgame 双弓"] --> D["Uber 低血"] --> E["Aspirational 毕业双捷"]
```

| 阶段 | 武器组 1 | 武器组 2 | 核心门槛 | 精魂预算 | 定位 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| **Starter 起步** | **希望之火**（The Flame of Hope）＋稀有 **灌注箭袋**（Primed Quiver） | 双 **砥鋒匕首**（Honed Dagger） | **憤怒的誕生**（Birth of Fury）＋项链至少 30 精魂 | 150 | 走位点燃毒气，低门槛转弓 |
| **Midgame 中期** | **希望之火**＋稀有 **灌注箭袋** | 双 **砥鋒匕首** | 项链至少 45 精魂，三色珠宝启动 **偷取視覺**（Stolen Sight） | 180 | 补致盲、削弱和回魔 |
| **Endgame 双弓** | **狂戰者之弓**（Warmonger Bow）＋稀有 **灌注箭袋** | **希望之火**，副手空置 | 双组配装目标 67 力 / 157 敏 / 115 智，**務實主義**（Pragmatism）配 **貝伊拉的悲痛**（Beira's Anguish） | 180 | 稀有弓输出，护符自动点燃 |
| **Uber endgame 低血** | **狂戰者之弓**＋稀有 **灌注箭袋** | **希望之火**＋**單挑法杖**（Dueling Wand） | **元素匯流**（Elemental Conflux）必连 **阿茲里的共融**（Atziri's Communion），点出 **秘能箭術**（Arcane Archery） | 240 | 低血增伤，法杖强化减抗 |
| **Aspirational 毕业双捷** | +4 投射物技能 **狂戰者之弓**＋**符文探求者之喚**（Runeseeker's Call） | **希望之火**＋顶级 **單挑法杖** | 镜子级弓、符文副手、低血与双捷体系 | 240 | **冰霜之捷**（Herald of Ice）＋**閃電之捷**（Herald of Thunder）清图 |

### 大件增伤倍率榜与推荐购买顺序（Upgrade Order）

倍率是 Fubgun 对相应装备和使用场景的估算。**獵首**对应高密度终局地图，**阿茲里的共融**对应低血体系。

| 排名 | 大件 | 参考倍率 |
| ---: | :--- | ---: |
| 1 | **獵首**（Headhunter） | 3× |
| 2 | **阿茲里的共融**（Atziri's Communion） | 2× |
| 3 | **符文探求者之喚**（Runeseeker's Call） | 1.5× |
| 4 | **儀式通道**（Rite of Passage） | ~1.3× |
| 5 | **蒼白君主的號令**（Pale Sovereign's Demand，中阶狂怒亲和 / moderate berserk affinity） | 1.3× |
| 6 | **信仰棱鏡**（Prism of Belief） | 1.2× |
| 7 | **沃拉娜的圍攻**（Vorana's Siege） | 1.15× |
| 8 | 投射物技能等级 +2 → +3 项链 | 1.1× |
| 9 | **毒氣箭矢**（Gas Arrow）宝石 20 → 21 级 | 1.1× |
| 10 | **她的宣告**（Her Declaration） | 1.1× |

1. 先买 **務實主義**，暂缓 **儀式通道**。用配套护符解放鞋位，取得 75% 冰冻／缓速减免、护符自动点燃、击杀获得 **猛攻**（Onslaught）、击杀回能量护盾，以及随机阿兹莫里灵体（Azmeri Spirit）增益。
2. 补齐稀有装备。缺伤害时优先补 **阿茲里的共融**（与 **元素匯流** 同时配置）、**沃拉娜的圍攻**、21 级 **毒氣箭矢** 或 **蒼白君主的號令**。
3. 买 **獵首**，再买 **符文探求者之喚**。

> [!CAUTION]
> - 拿到 **獵首** 或 **符文探求者之喚** 之前，继续使用 **希望之火**，别提前换稀有弓。
> - **寒霜爆**（Frost Bomb）和 **元素要害**（Elemental Weakness）都必须升到 **19 级**才对终局首领生效。
> - 缺属性时用 **傳承．灰製**（Legacy of Greymake），提供 **+50 全属性**。

## 二、共通机制、昇華与刷图／首领循环

### 潛伏者 8/8 昇華顺序

| 阶段 | 第 1 升 | 第 2 升 | 第 3 升 | 第 4 升 |
| :--- | :--- | :--- | :--- | :--- |
| Starter / Midgame | **專業規劃** | **目標：卡迪根的熔爐**，选 **卡爾葛之痕** | **宏偉劫盜**，选 **卡迪根的巨作** | **偷取視覺**，需 Midgame 的击中致盲 **綠寶石** |
| Endgame / Uber endgame / Aspirational | **專業規劃** | **偷取視覺** | **目標：卡迪根的熔爐**，选 **卡爾葛之痕** | **宏偉劫盜**，选 **卡迪根的巨作** |

- **專業規劃**（Expert Planning）让非立即生效的冷却技能使用次数 +1，冷却恢复速度提高 30%。
- **偷取視覺**（Stolen Sight）要求存在范围内有被致盲的敌人。被你致盲的敌人暴击率降低 30%。
- **目標：卡迪根的熔爐**（Target: Cadigan's Forge）让胸甲每 5 点护甲或闪避提供 1 点最大 **符文護盾**（Runic Ward），每 5 点能量护盾提供 2 点。所选技能的符文护盾消耗效率提高 100%，**卡爾葛之痕**（Remnants of Kalguur）及其辅助零精魂保留。
- **宏偉劫盜**（The Grand Heist）选择 **卡迪根的巨作**（Cadigan's Masterwork）。毕业版沿用此昇華顺序，技能栏改配双捷。

### 三珠宝联动与精魂口径

用 **增幅液態憂鬱**（Potent Liquid Melancholy）分别在 **綠寶石**（Emerald）洗出击中致盲（Blind on Hit）、在 **紅寶石**（Ruby）洗出击中削弱（Debilitate）。绿宝石让 **偷取視覺** 生效，红宝石词缀要求同时镶嵌绿宝石与 **藍寶石**（Sapphire）。Starter 先用双绿宝石，Midgame 配齐三色。毕业样装的珠宝取舍见第七节。

精魂预算按规划器技能标价合计。扣除熔爐免除的 **卡爾葛之痕** 30 精魂后，只计技能本体，五档依次为 **120 / 150 / 150 / 210 / 210**。辅助保留以实装面板为准。

### 刷图与首领操作

- **刷图**用组 1 连射 **毒氣箭矢**。Starter 与 Midgame 靠鞋子赋予的 **火焰行者**（Flamewalker）走位点燃。进入 **務實主義**体系后可用 **貝伊拉的悲痛**接管自动点燃，毕业版再用 **冰霜之捷**＋**閃電之捷**清场。
- **首领**开战前切组 2 预放 19 级 **寒霜爆**与 **元素要害**。Starter / Midgame 用组 1 铺 **燃焰漩渦**（Blazing Vortex），后三档用组 2 铺。全程保持漩涡落地，切回组 1 连射 **毒氣箭矢**，及时补曝晒、诅咒和漩涡。

## 三、Starter 起步版

[查看 Mobalytics Starter 配置](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow)

样装使用 76 级天赋树。剧情约 50 级能装备 **希望之火**时即可转型。第四升预留 **偷取視覺**，换上 Midgame 的击中致盲 **綠寶石**后启用。

### 装备与词缀

| 顺序 | 部位与底材 | 重点词缀与符文 |
| :--- | :--- | :--- |
| 1 | 头盔 · **巫術頭冠**（Sorcerous Tiara） | 样装 314 ES。**斯卡沃的侵蝕符文**（Saqawal's Rune of Erosion）提供 +25% 曝晒效果。可找固定与百分比 ES、生命、火抗、智慧、降低属性需求。 |
| 2 | 组 1 主手 · **希望之火**（The Flame of Hope） | **部落弓**（Tribal Bow）。火伤符文，弓攻击额外射一箭、目标可多承受 1 层中毒；赋予 12 级 **燃焰漩渦** 和 **火之化身**（Avatar of Fire）。附加 (152–195) 至 (449–517) 火伤、13–18% 攻速，点燃在 0.5 秒内扩散至 2 米、点燃伤害加快 50–100%。可用 **完美熔劑**（Perfect Flux）提高赋予技能的等级。 |
| 3 | 左戒 · **紅玉戒指**（Ruby Ring） | 攻击附加物理伤害、生命、命中、敏捷、稀有度、闪抗。 |
| 4 | 右戒 · **紅玉戒指**（Ruby Ring） | 攻击附加闪电／物理伤害、百分比混沌伤害、三元素抗性。 |
| 5 | 胸甲 · **訓鷹者外衣**（Falconer's Jacket） | 两颗 18% 护甲／闪避／ES 符文。5% 移速、T1 闪避／ES、敏捷、闪抗。 |
| 6 | 手套 · **潛獵護腕**（Stalking Bracers） | 样装 178 闪避，**高階風暴符文**（Greater Storm Rune）提供 +18% 闪抗。攻击附加火伤、稀有度、生命、魔力、冰抗、攻速。 |
| 7 | 鞋 · **憤怒的誕生**（Birth of Fury） | 腐化 **岩石脛甲**（Stone Greaves），冰抗及闪抗符文。赋予 9 级 **火焰行者** 自动点燃，20% 移速、护甲、生命、火抗、25% 护甲作用于火焰伤害，并免疫 **易燃**（Flammability）。 |
| 8 | 腰带 · **實用腰帶**（Utility Belt） | 20% 药剂恢复立即生效，1–3 个护符栏位；补生命、力量、冰抗、闪抗。 |
| 9 | 组 1 副手 · **灌注箭袋**（Primed Quiver） | 稀有箭袋找攻击附加火焰／物理伤害、弓伤、攻速、投射物技能 +1。 |
| 10 | 项链 · **翠玉護身符**（Jade Amulet） | 痕迹效果、生命、精魂、冰抗、投射物技能 +2、稀有度。至少 **30 精魂**。样装涂油 **暴烈衝擊**（Explosive Impact），原作者推荐 **磨礪之刃**（Honed Blade）。 |
| 11 | 组 2 主手 · **砥鋒匕首**（Honed Dagger） | 26–28% 攻速、+31–33 智慧，用于切组施放 **寒霜爆** 与 **元素要害**。 |
| 12 | 组 2 副手 · **砥鋒匕首**（Honed Dagger） | 同样优先 26–28% 攻速、+31–33 智慧。减益技能锁定组 2。 |

### 药剂、3 护符与 2 颗珠宝

| 物品（繁中／英文） | 配置 |
| :--- | :--- |
| **終極生命藥劑**（Ultimate Life Flask） | 优先 28–30% 恢复立即生效与击杀充能。 |
| **終極魔力藥劑**（Ultimate Mana Flask） | 优先恢复量与最大充能。 |
| **解凍護符**（Thawing Charm） | 冻结时触发。 |
| **斧頭之隕**（The Fall of the Axe） | 传奇 **白銀護符**（Silver Charm），受缓速时提供 **猛攻**（Onslaught）。 |
| **滅火護符**（Dousing Charm） | 点燃时触发。 |
| 1 · **綠寶石**（Emerald） | 优先弓伤与魔力偷取，可补闪电穿透和生命药剂充能。 |
| 2 · **綠寶石**（Emerald） | 优先弓伤、元素伤害、攻速与回魔。 |

### 9 技能与辅助连法

**辅助容量**　力 45 / 敏 45 / 智 40　　**精魂预算**　150

主攻先连表内四颗辅助。刷图可加 **遠程射擊 II**（Longshot II），打首领或远征可加 **近身戰 II**（Close Combat II），后续升级为 **沃拉娜的圍攻**（Vorana's Siege）。

| 技能（繁中／英文） | 武器组、等级与精魂 | 辅助连法（按原帖逐行顺序） |
| :--- | :--- | :--- |
| **毒氣箭矢**（Gas Arrow） | 组 1 · 20 级 | **火焰同調**（Fire Attunement）<br>**元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II）<br>**火焰專精**（Fire Mastery） |
| **燃焰漩渦**（Blazing Vortex） | 组 1 · 弓赋予 | **多重射擊 II**（Multishot II）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**集中範圍**（Concentrated Area）<br>**耐久 II**（Durability II） |
| **幻影投射**（Projected Mirage） | 组 1 · 精魂 60 | **毒氣箭矢**（Gas Arrow）〔插槽主动技能〕<br>**集中範圍**（Concentrated Area）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**元素武裝 II**（Elemental Armament II） |
| **卡爾葛之痕**（Remnants of Kalguur） | 20 级 · 标价 30，熔爐减为 0 | **精準 II**（Precision II）<br>**藥草學 II**（Herbalism II）<br>**清晰 II**（Clarity II）<br>**冷靜**（Cool Headed） |
| **寒霜爆**（Frost Bomb） | 组 2 · 19 级 · 曝晒 | **強力曝曬**（Potent Exposure）<br>**延長持續時間 II**（Prolonged Duration II）<br>**範圍擴大 II**（Magnified Area II） |
| **元素要害**（Elemental Weakness） | 组 2 · 19 级 · 降抗 | **效率 II**（Efficiency II）<br>**延長持續時間 II**（Prolonged Duration II）<br>**強效詛咒**（Heightened Curse）<br>**詛咒地面**（Cursed Ground） |
| **風魔舞者**（Wind Dancer） | 12 级 · 精魂 30 | **擊退**（Knockback） |
| **鬼魂之舞**（Ghost Dance） | 17 级 · 精魂 30 | **冷卻時間恢復 II**（Cooldown Recovery II） |
| **暗影斗篷**（Shroud） | 组 2 · 位移 | **盛怒 III**（Rage III）<br>**隱匿**（Conceal）<br>**疾速攻擊 II**（Rapid Attacks II） |

### 天赋树与 27 个显著天赋

**主干剩余 24/123 · 组 1：22/24（剩余 2/24） · 组 2：22/24（剩余 2/24） · 昇華 8/8。**

![毒氣箭矢 · Starter 起步版天赋树](images/gas_arrow/tree_01_starter.png)

[直达 Mobalytics Starter 起步版交互式天赋树](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow#f64af3bd-bbcb-43bd-8ca2-3070f621260e-passive-tree-0)

1. **靈巧雙手**（Nimble Hands），敏捷与智慧各 +5，技能速度提高 8%。
2. **正念覺察**（Mindful Awareness），闪避与能量护盾各提高 24%。
3. **影行**（Shadewalk），敏捷与智慧各 +5，魔力回复率提高 15%，移速提高 4%。
4. **欺詐面具**（Subterfuge Mask），头盔每 1 点装备能量护盾提供 1 点闪避。
5. **敏捷演替**（Agile Succession），攻速提高 6%；近期击中过敌人时，闪避提高 30%。
6. **催化**（Catalysis），元素攻击伤害提高 20%，承受的物理击中伤害中 5% 转为一种随机元素伤害。
7. **駕馭元素**（Harness the Elements），敌人身上每有一种元素异常，伤害提高 20%。
8. **光譜守護**（Spectral Ward），胸甲每 12 点装备闪避提供 1 点最大能量护盾。
9. **謹慎施法**（Conservative Casting），魔力回复率提高 20%，魔力消耗效率提高 15%。
10. **閃閃發光**（Shimmering），能量护盾充能开始速度加快 10%；近期未被击中时闪避提高 20%，拥有能量护盾时移速提高 3%。
11. **審慎計畫**（Careful Planning），技能速度提高 5%，冷却恢复速度提高 15%。
12. **眩旋橫掃**（Dizzying Sweep），武器组 1；攻击范围伤害提高 20%，攻击范围提高 10%。
13. **致盲打擊**（Blinding Strike），武器组 1；攻击伤害提高 20%，致盲效果和晕眩累积各提高 10%。
14. **十重打擊**（Tenfold Attacks），武器组 1；力量 +10，攻速提高 4%；近期击中过敌人时，攻速再提高 6%。
15. **連續攻擊**（Concussive Attack），武器组 1；攻击伤害提高 25%，晕眩累积提高 15%。
16. **癱瘓打擊**（Maiming Strike），武器组 1；攻击伤害提高 25%，击中时有 25% 几率瘫痪。
17. **吸收之力**（Imbibed Power），武器组 1；过去 8 秒用过药剂时攻速提高 6%；过去 8 秒用过生命药剂时伤害提高 25%。
18. **殺手本能**（Killer Instinct），武器组 1；满血时攻击伤害提高 40%，低血时提高 60%。
19. **剝離防禦**（Stripped Defences），武器组 2；曝晒额外降低 5% 抗性。
20. **過度曝曬**（Overexposure），武器组 2；曝晒效果提高 40%。
21. **來自暗影**（From the Shadows），武器组 2；伏击技能伤害提高 30%；近期破除潜行时闪避提高 30%，潜行时移速提高 6%。
22. **加速**（Acceleration），技能速度提高 6%，移速提高 3%。
23. **無形**（Immaterial），拥有能量护盾时闪避提高 30%；过去 2 秒内开始能量护盾充能时，闪避提高 50%。
24. **狂亂延伸**（Frantic Reach），攻击范围提高 15%，命中率降低 20%。
25. **羽毛箭羽**（Feathered Fletching），投射物速度的提高与降低同样作用于弓伤害。
26. **惡性創傷**（Vile Wounds），对带异常状态的敌人，击中伤害提高 33%。
27. **一箭穿心**（Pierce the Heart），箭矢额外穿透 1 个目标。

## 四、Midgame 中期过渡版

[查看 Mobalytics Midgame 配置](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2Cdefault-variant)

武器组沿用起步版。先配齐三色珠宝，再用至少 45 精魂的项链开启 **魔力痕跡**。

### 装备与词缀

| 顺序 | 部位与底材 | 重点词缀与符文 |
| :--- | :--- | :--- |
| 1 | 头盔 · **巫術頭冠**（Sorcerous Tiara） | 样装 314 ES。可找固定与百分比 ES、生命、火抗、智慧、降低属性需求。 |
| 2 | 组 1 主手 · **希望之火**（The Flame of Hope） | **部落弓**（Tribal Bow）。火伤符文，弓攻击额外射一箭、目标可多承受 1 层中毒；赋予 12 级 **燃焰漩渦** 和 **火之化身**（Avatar of Fire）。附加 (152–195) 至 (449–517) 火伤、13–18% 攻速，点燃在 0.5 秒内扩散至 2 米、点燃伤害加快 50–100%。可用 **完美熔劑**（Perfect Flux）提高赋予技能的等级。 |
| 3 | 左戒 · **紅玉戒指**（Ruby Ring） | 攻击附加物理伤害、生命、命中、敏捷、稀有度、闪抗。 |
| 4 | 右戒 · **紅玉戒指**（Ruby Ring） | 攻击附加闪电／物理伤害、百分比混沌伤害、三元素抗性。 |
| 5 | 胸甲 · **訓鷹者外衣**（Falconer's Jacket） | 样装 1157 闪避／350 ES，两颗 18% 护甲／闪避／ES 符文。5% 移速、T1 闪避／ES、敏捷、闪抗。 |
| 6 | 手套 · **潛獵護腕**（Stalking Bracers） | 样装 178 闪避，**高階風暴符文**（Greater Storm Rune）提供 +18% 闪抗。攻击附加火伤、稀有度、生命、魔力、冰抗、攻速。 |
| 7 | 鞋 · **憤怒的誕生**（Birth of Fury） | 腐化 **岩石脛甲**（Stone Greaves），冰抗及闪抗符文。赋予 9 级 **火焰行者** 自动点燃，20% 移速、护甲、生命、火抗、25% 护甲作用于火焰伤害，并免疫 **易燃**（Flammability）。 |
| 8 | 腰带 · **實用腰帶**（Utility Belt） | 20% 药剂恢复立即生效，1–3 个护符栏位；补生命、力量、冰抗、闪抗。 |
| 9 | 组 1 副手 · **灌注箭袋**（Primed Quiver） | 稀有箭袋找攻击附加火焰／物理伤害、弓伤、攻速、投射物技能 +1。 |
| 10 | 项链 · **翠玉護身符**（Jade Amulet） | 痕迹效果、生命、精魂、冰抗、投射物技能 +2、稀有度。至少 **45 精魂**，以开启 **魔力痕跡**（Mana Remnants）。涂油 **暴烈衝擊**（Explosive Impact）或 **磨礪之刃**（Honed Blade）。 |
| 11 | 组 2 主手 · **砥鋒匕首**（Honed Dagger） | 26–28% 攻速、+31–33 智慧，用于切组施放 **寒霜爆** 与 **元素要害**。 |
| 12 | 组 2 副手 · **砥鋒匕首**（Honed Dagger） | 同样优先 26–28% 攻速、+31–33 智慧。减益技能锁定组 2。 |

### 药剂、3 护符与 3 颗珠宝

| 物品（繁中／英文） | 配置 |
| :--- | :--- |
| **終極生命藥劑**（Ultimate Life Flask） | 优先 28–30% 恢复立即生效与击杀充能。 |
| **終極魔力藥劑**（Ultimate Mana Flask） | 优先恢复量与最大充能。 |
| **解凍護符**（Thawing Charm） | 冻结时触发。 |
| **斧頭之隕**（The Fall of the Axe） | 传奇 **白銀護符**（Silver Charm），受缓速时提供 **猛攻**（Onslaught）。 |
| **滅火護符**（Dousing Charm） | 点燃时触发。 |
| **藍寶石**（Sapphire） | 百分比最大 ES、元素伤害、暴击伤害加成、魔力回复。 |
| **紅寶石**（Ruby） | 攻击伤害、存在范围、暴击伤害加成。用 **增幅液態憂鬱**洗击中削弱，需同时镶嵌 **綠寶石**与 **藍寶石**。 |
| **綠寶石**（Emerald） | 用 **增幅液態憂鬱**洗击中致盲，启动 **偷取視覺**。 |

进阶时可补 **水井之心**（Heart of the Well）与 **蒼白君主的號令**（Pale Sovereign's Demand）。

### 10 技能与辅助连法

**辅助容量**　力 55 / 敏 55 / 智 50　　**精魂预算**　180

增加 **魔力痕跡**，并给 **幻影投射**加上 **沉重投射物 II**（Heavy Projectiles II）。

| 技能（繁中／英文） | 武器组、等级与精魂 | 辅助连法（按原帖逐行顺序） |
| :--- | :--- | :--- |
| **毒氣箭矢**（Gas Arrow） | 组 1 · 20 级 | **火焰同調**（Fire Attunement）<br>**元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II）<br>**火焰專精**（Fire Mastery）<br>**近身戰 II**（Close Combat II） |
| **燃焰漩渦**（Blazing Vortex） | 组 1 · 弓赋予 | **多重射擊 II**（Multishot II）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**集中範圍**（Concentrated Area）<br>**耐久 II**（Durability II） |
| **幻影投射**（Projected Mirage） | 组 1 · 精魂 60 | **毒氣箭矢**（Gas Arrow）〔插槽主动技能〕<br>**集中範圍**（Concentrated Area）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II） |
| **卡爾葛之痕**（Remnants of Kalguur） | 20 级 · 标价 30，熔爐减为 0 | **精準 II**（Precision II）<br>**藥草學 II**（Herbalism II）<br>**活力 II**（Vitality II）<br>**清晰 II**（Clarity II）<br>**冷靜**（Cool Headed） |
| **寒霜爆**（Frost Bomb） | 组 2 · 19 级 · 曝晒 | **強力曝曬**（Potent Exposure）<br>**延長持續時間 II**（Prolonged Duration II）<br>**範圍擴大 II**（Magnified Area II） |
| **元素要害**（Elemental Weakness） | 组 2 · 19 级 · 降抗 | **效率 II**（Efficiency II）<br>**延長持續時間 II**（Prolonged Duration II）<br>**強效詛咒**（Heightened Curse）<br>**詛咒地面**（Cursed Ground） |
| **風魔舞者**（Wind Dancer） | 12 级 · 精魂 30 | **擊退**（Knockback） |
| **鬼魂之舞**（Ghost Dance） | 17 级 · 精魂 30 | **冷卻時間恢復 II**（Cooldown Recovery II） |
| **暗影斗篷**（Shroud） | 组 2 · 位移 | **隱匿**（Conceal）<br>**疾速攻擊 II**（Rapid Attacks II） |
| **魔力痕跡**（Mana Remnants） | 精魂 30 | **豐沛痕跡 II**（Abundant Remnants II）<br>**和諧殘跡 II**（Harmonic Remnants II）<br>**痕跡強度**（Remnant Potency） |

### 天赋树与 29 个显著天赋

**主干剩余 11/123 · 组 1：23/24（剩余 1/24） · 组 2：22/24（剩余 2/24） · 昇華 8/8。**

![毒氣箭矢 · Midgame 中期过渡版天赋树](images/gas_arrow/tree_02_midgame.png)

[直达 Mobalytics Midgame 中期过渡版交互式天赋树](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2Cdefault-variant#739a0a0f-6bd0-4807-8096-eee5ae1617ec-passive-tree-1)

1. **靈巧雙手**（Nimble Hands），敏捷与智慧各 +5，技能速度提高 8%。
2. **正念覺察**（Mindful Awareness），闪避与能量护盾各提高 24%。
3. **影行**（Shadewalk），敏捷与智慧各 +5，魔力回复率提高 15%，移速提高 4%。
4. **欺詐面具**（Subterfuge Mask），头盔每 1 点装备能量护盾提供 1 点闪避。
5. **敏捷演替**（Agile Succession），攻速提高 6%；近期击中过敌人时，闪避提高 30%。
6. **催化**（Catalysis），元素攻击伤害提高 20%，承受的物理击中伤害中 5% 转为一种随机元素伤害。
7. **一箭穿心**（Pierce the Heart），箭矢额外穿透 1 个目标。
8. **駕馭元素**（Harness the Elements），敌人身上每有一种元素异常，伤害提高 20%。
9. **風箏高手**（Kite Runner），投射物速度和伤害各提高 15%，移速提高 3%。
10. **光譜守護**（Spectral Ward），胸甲每 12 点装备闪避提供 1 点最大能量护盾。
11. **謹慎施法**（Conservative Casting），魔力回复率提高 20%，魔力消耗效率提高 15%。
12. **閃閃發光**（Shimmering），能量护盾充能开始速度加快 10%；近期未被击中时闪避提高 20%，拥有能量护盾时移速提高 3%。
13. **審慎計畫**（Careful Planning），技能速度提高 5%，冷却恢复速度提高 15%。
14. **眩旋橫掃**（Dizzying Sweep），武器组 1；攻击范围伤害提高 20%，攻击范围提高 10%。
15. **致盲打擊**（Blinding Strike），武器组 1；攻击伤害提高 20%，致盲效果和晕眩累积各提高 10%。
16. **十重打擊**（Tenfold Attacks），武器组 1；力量 +10，攻速提高 4%；近期击中过敌人时，攻速再提高 6%。
17. **連續攻擊**（Concussive Attack），武器组 1；攻击伤害提高 25%，晕眩累积提高 15%。
18. **癱瘓打擊**（Maiming Strike），武器组 1；攻击伤害提高 25%，击中时有 25% 几率瘫痪。
19. **吸收之力**（Imbibed Power），武器组 1；过去 8 秒用过药剂时攻速提高 6%；过去 8 秒用过生命药剂时伤害提高 25%。
20. **殺手本能**（Killer Instinct），武器组 1；满血时攻击伤害提高 40%，低血时提高 60%。
21. **剝離防禦**（Stripped Defences），武器组 2；曝晒额外降低 5% 抗性。
22. **過度曝曬**（Overexposure），武器组 2；曝晒效果提高 40%。
23. **來自暗影**（From the Shadows），武器组 2；伏击技能伤害提高 30%；近期破除潜行时闪避提高 30%，潜行时移速提高 6%。
24. **加速**（Acceleration），技能速度提高 6%，移速提高 3%。
25. **無形**（Immaterial），拥有能量护盾时闪避提高 30%；过去 2 秒内开始能量护盾充能时，闪避提高 50%。
26. **狂亂延伸**（Frantic Reach），攻击范围提高 15%，命中率降低 20%。
27. **羽毛箭羽**（Feathered Fletching），投射物速度的提高与降低同样作用于弓伤害。
28. **干擾目標**（Distracted Target），对致盲敌人的击中伤害提高 20%；伏击技能伤害提高 20%。
29. **混亂攻擊**（Disorientation），武器组 1；对致盲敌人的击中伤害提高 25%；致盲效果提高 25%。

## 五、Endgame 终局双弓版

[查看 Mobalytics Endgame 配置](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2C1)

双武器组都以 **67 力 / 157 敏 / 115 智**为配装基线。样装 **狂戰者之弓**要求 **163 敏**，组 1 须满足该弓的实际需求。换鞋前先确认 **務實主義**已通过 **貝伊拉的悲痛**提供自动点燃。

### 装备与词缀

| 顺序 | 部位与底材 | 重点词缀与符文 |
| :--- | :--- | :--- |
| 1 | 腰带 · **獵首**（Headhunter） | **重革腰帶**（Heavy Belt），晕眩门槛、生命、力量与敏捷；击杀稀有怪后获得其词缀 60 秒。 |
| 2 | 鞋 · **絲克瑪便鞋**（Sekhema Sandals） | 样装 286 ES，需求 80 级／108 智；冰抗、闪抗符文。35% 移速、高 ES、冰抗、火抗、稀有度。 |
| 3 | 手套 · **潛獵護腕**（Stalking Bracers） | 闪抗符文，攻击附加火焰与闪电伤害、生命、稀有度、冰抗、攻速。 |
| 4 | 左戒 · **紅玉戒指**（Ruby Ring） | 攻击附加物理与火焰伤害、生命、稀有度、闪抗。 |
| 5 | 右戒 · **紅玉戒指**（Ruby Ring） | 攻击附加闪电与物理伤害、稀有度、三元素抗性。 |
| 6 | 头盔 · **先祖頭冠**（Ancestral Tiara） | 样装 362 ES，需求 80 级／115 智。插 **斯卡沃的侵蝕符文**（Saqawal's Rune of Erosion），+25% 曝晒效果，找高 ES、生命、火抗、智慧、稀有度。 |
| 7 | 胸甲 · **務實主義**（Pragmatism） | **聖賢重鎧**（Maji Platemail），需求 65 级／67 力／67 敏。20% 护甲／闪避／ES 符文与 12% 稀有度符文；200–260% 护甲与闪避、10–20% 全元素抗性、+17% 混沌抗性、+1–3 护符栏位。护符无法使用，由所装备的护符赋予野林增益（Wildwood Empowerment）。 |
| 8 | 组 1 主手 · **狂戰者之弓**（Warmonger Bow） | 样装物理伤害 340–537，需求 77 级／163 敏。两颗 20% 物伤符文；T1 百分比物伤、物理点伤、物伤／命中复合词缀、攻击技能 +2、攻速。 |
| 9 | 组 2 主手 · **希望之火**（The Flame of Hope） | 5% 攻速符文，自带 12 级 **燃焰漩渦**。 |
| 10 | 组 1 副手 · 稀有 **灌注箭袋**（Primed Quiver） | 隐含 7–10% 攻速。攻击附加 (1–4) 至 (60–71) 闪电伤害、41–45% 弓技能伤害、10–17% 投射物速度、所有投射物技能等级 +1、14–16% 攻速、+34–36 敏捷。 |
| 11 | 项链 · **翠玉護身符**（Jade Amulet） | 涂油 **澤洛克之贈**（Zarokh's Gift）。百分比最大 ES、+47–50 精魂、冰抗、投射物技能 +3、稀有度。 |
| 12 | 组 2 副手 | 空置。 |

### 药剂、6 护符与过渡珠宝

| 物品（繁中／英文） | 配置 |
| :--- | :--- |
| **終極生命藥劑**（Ultimate Life Flask） | 优先 28–30% 恢复立即生效与击杀充能。 |
| **終極魔力藥劑**（Ultimate Mana Flask） | 优先恢复量与最大充能。 |
| **解凍護符**（Thawing Charm） | 冻结相关护符。 |
| **斧頭之隕**（The Fall of the Axe） | 传奇 **白銀護符**（Silver Charm），受缓速时提供 **猛攻**（Onslaught）。 |
| **萌芽希望**（Nascent Hope） | 传奇 **解凍護符**（Thawing Charm）。 |
| **貝伊拉的悲痛**（Beira's Anguish） | 传奇 **滅火護符**（Dousing Charm），配合 **務實主義**自动点燃毒气。 |
| **白銀護符**（Silver Charm） | 普通护符。 |
| **儀式通道**（Rite of Passage） | 传奇 **黃金護符**（Golden Charm），15% 稀有度，使用时由阿兹莫里的灵体附身 10–20 秒。 |
| **藍寶石**（Sapphire） | 百分比最大 ES、元素伤害、暴击伤害加成、魔力回复。 |
| **紅寶石**（Ruby） | 攻击伤害、存在范围、暴击伤害加成。用 **增幅液態憂鬱**洗击中削弱，需同时镶嵌 **綠寶石**与 **藍寶石**。 |
| **綠寶石**（Emerald） | 用 **增幅液態憂鬱**洗击中致盲，启动 **偷取視覺**。 |

护符按实装栏位搭配，优先保留 **貝伊拉的悲痛**。本档沿用 Midgame 的三色珠宝作为过渡。

### 9 技能与辅助连法

**辅助容量**　力 45 / 敏 50 / 智 50　　**精魂预算**　180

技能连法沿用上一版终局配置。两项首领减益按本次实战要求升到 19 级。

| 技能（繁中／英文） | 武器组、等级与精魂 | 辅助连法（按原帖逐行顺序） |
| :--- | :--- | :--- |
| **毒氣箭矢**（Gas Arrow） | 组 1 · 20 级 | **沃拉娜的圍攻**（Vorana's Siege）<br>**元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II）<br>**火焰專精**（Fire Mastery）<br>**近身戰 II**（Close Combat II） |
| **燃焰漩渦**（Blazing Vortex） | 组 2 · 弓赋予 | **多重射擊 II**（Multishot II）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**集中範圍**（Concentrated Area）<br>**耐久 II**（Durability II）<br>**疾速攻擊 II**（Rapid Attacks II） |
| **幻影投射**（Projected Mirage） | 组 1 · 精魂 60 | **毒氣箭矢**（Gas Arrow）〔插槽主动技能〕<br>**集中範圍**（Concentrated Area）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II） |
| **卡爾葛之痕**（Remnants of Kalguur） | 常驻 · 20 级 · 标价 30，熔爐减为 0 | **精準 II**（Precision II）<br>**藥草學 II**（Herbalism II）<br>**她的宣告**（Her Declaration）<br>**清晰 II**（Clarity II）<br>**冷靜**（Cool Headed） |
| **寒霜爆**（Frost Bomb） | 组 2 · 曝晒 · 19 级 | **強力曝曬**（Potent Exposure）<br>**延長持續時間 II**（Prolonged Duration II）<br>**範圍擴大 II**（Magnified Area II） |
| **元素要害**（Elemental Weakness） | 组 2 · 降抗 · 19 级 | **效率 II**（Efficiency II）<br>**延長持續時間 II**（Prolonged Duration II）<br>**強效詛咒**（Heightened Curse）<br>**詛咒地面**（Cursed Ground） |
| **風魔舞者**（Wind Dancer） | 常驻 · 12 级 · 精魂 30 | **擊退**（Knockback） |
| **鬼魂之舞**（Ghost Dance） | 常驻 · 17 级 · 精魂 30 | **冷卻時間恢復 II**（Cooldown Recovery II） |
| **魔力痕跡**（Mana Remnants） | 常驻，可按精魂启用 · 精魂 30 | **豐沛痕跡 II**（Abundant Remnants II）<br>**和諧殘跡 II**（Harmonic Remnants II）<br>**痕跡強度**（Remnant Potency I） |

### 天赋树与 31 个显著天赋

**主干剩余 5/123 · 组 1：22/24（剩余 2/24） · 组 2：20/24（剩余 4/24） · 昇華 8/8。**

![毒氣箭矢 · Endgame 终局双弓版天赋树](images/gas_arrow/tree_03_endgame.png)

[直达 Mobalytics Endgame 终局双弓版交互式天赋树](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2C1#79c62724-c980-4367-9562-86c107c0e4d0-passive-tree-2)

1. **靈巧雙手**（Nimble Hands），敏捷与智慧各 +5，技能速度提高 8%。
2. **正念覺察**（Mindful Awareness），闪避与能量护盾各提高 24%。
3. **影行**（Shadewalk），敏捷与智慧各 +5，魔力回复率提高 15%，移速提高 4%。
4. **欺詐面具**（Subterfuge Mask），头盔每 1 点装备能量护盾提供 1 点闪避。
5. **敏捷演替**（Agile Succession），攻速提高 6%；近期击中过敌人时，闪避提高 30%。
6. **催化**（Catalysis），元素攻击伤害提高 20%，承受的物理击中伤害中 5% 转为一种随机元素伤害。
7. **狙擊手**（Sniper），箭矢随飞行距离获得暴击伤害加成，7 米时最高 50%。
8. **一箭穿心**（Pierce the Heart），箭矢额外穿透 1 个目标。
9. **駕馭元素**（Harness the Elements），敌人身上每有一种元素异常，伤害提高 20%。
10. **風箏高手**（Kite Runner），投射物速度和伤害各提高 15%，移速提高 3%。
11. **光譜守護**（Spectral Ward），胸甲每 12 点装备闪避提供 1 点最大能量护盾。
12. **謹慎施法**（Conservative Casting），魔力回复率提高 20%，魔力消耗效率提高 15%。
13. **閃閃發光**（Shimmering），能量护盾充能开始速度加快 10%；近期未被击中时闪避提高 20%，拥有能量护盾时移速提高 3%。
14. **審慎計畫**（Careful Planning），技能速度提高 5%，冷却恢复速度提高 15%。
15. **眩旋橫掃**（Dizzying Sweep），武器组 1；攻击范围伤害提高 20%，攻击范围提高 10%。
16. **致盲打擊**（Blinding Strike），武器组 1；攻击伤害提高 20%，致盲效果和晕眩累积各提高 10%。
17. **十重打擊**（Tenfold Attacks），武器组 1；力量 +10，攻速提高 4%；近期击中过敌人时，攻速再提高 6%。
18. **連續攻擊**（Concussive Attack），武器组 1；攻击伤害提高 25%，晕眩累积提高 15%。
19. **癱瘓打擊**（Maiming Strike），武器组 1；攻击伤害提高 25%，击中时有 25% 几率瘫痪。
20. **殺手本能**（Killer Instinct），武器组 1；满血时攻击伤害提高 40%，低血时提高 60%。
21. **剝離防禦**（Stripped Defences），武器组 2；曝晒额外降低 5% 抗性。
22. **過度曝曬**（Overexposure），武器组 2；曝晒效果提高 40%。
23. **加速**（Acceleration），技能速度提高 6%，移速提高 3%。
24. **無形**（Immaterial），拥有能量护盾时闪避提高 30%；过去 2 秒内开始能量护盾充能时，闪避提高 50%。
25. **狂亂延伸**（Frantic Reach），攻击范围提高 15%，命中率降低 20%。
26. **羽毛箭羽**（Feathered Fletching），投射物速度的提高与降低同样作用于弓伤害。
27. **惡性創傷**（Vile Wounds），对带异常状态的敌人，击中伤害提高 33%。
28. **逃逸速度**（Escape Velocity），闪避提高 30%；移速提高 3%。
29. **干擾目標**（Distracted Target），对致盲敌人的击中伤害提高 20%；伏击技能伤害提高 20%。
30. **換腦化學**（Altered Brain Chemistry），魔力药剂的魔力恢复量提高 40%；过去 8 秒用过魔力药剂时，魔力恢复率提高 10%。
31. **混亂攻擊**（Disorientation），武器组 1；对致盲敌人的击中伤害提高 25%；致盲效果提高 25%。

## 六、Uber endgame 终极低血版

[查看 Mobalytics Uber endgame 配置](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2Cde6aefa8-6928-4cf3-9254-5f8cac7f954d)

转低血前备齐 **元素匯流**＋**阿茲里的共融**。组 1 用稀有 **灌注箭袋**，买得起 **符文探求者之喚**时再作为毕业副手。**秘能箭術**让组 2 的弓能配 **單挑法杖**。

### 装备与词缀

| 顺序 | 部位与底材 | 重点词缀与符文 |
| :--- | :--- | :--- |
| 1 | 头盔 · **先祖頭冠**（Ancestral Tiara） | 样装 409 ES。插 **斯卡沃的侵蝕符文**（Saqawal's Rune of Erosion），+25% 曝晒效果。 |
| 2 | 组 1 主手 · **狂戰者之弓**（Warmonger Bow） | 常规非腐化，两颗 20% 物伤符文。闪电／物理点伤、百分比物伤、攻速、攻击技能 +2、暴击率。 |
| 3 | 组 2 主手 · **希望之火**（The Flame of Hope） | 5% 攻速符文，装备样例赋予 12 级 **燃焰漩渦**；技能页的成型配置显示 20 级。 |
| 4 | 左戒 · **黃玉戒指**（Topaz Ring） | 攻击附加火焰及闪电伤害、稀有度、火抗、智慧。 |
| 5 | 右戒 · **紫晶戒指**（Amethyst Ring） | 攻击附加冰冷及火焰伤害、稀有度、冰抗及闪抗。 |
| 6 | 项链 · **恆星項鍊**（Stellar Amulet） | 隐含 +5–7 全属性，涂油 **澤洛克之贈**（Zarokh's Gift）。45–50% 最大 ES、43–46 精魂、+21–22 全属性、+15–16% 全元素抗、投射物技能等级 +3。 |
| 7 | 胸甲 · **務實主義**（Pragmatism） | 样装 1294 护甲／1179 闪避，12% 稀有度符文与 20% 护甲／闪避／ES 符文。 |
| 8 | 手套 · **宏偉護腕**（Grand Bracers） | 样装 186 闪避，+22% 火抗符文。攻击附加火焰、闪电、物理三种点伤，补冰抗、敏捷、稀有度。 |
| 9 | 腰带 · **獵首**（Headhunter） | 原帖为腐化样品。 |
| 10 | 鞋 · **絲克瑪便鞋**（Sekhema Sandals） | 样装 315 ES，5% 移速符文。35% 移速、高 ES、智慧、稀有度、闪抗。 |
| 11 | 组 1 副手 · 稀有 **灌注箭袋**（Primed Quiver） | 隐含 7–10% 攻速。41–45% 弓伤、31–40% 投射物速度、攻击附加 (1–4) 至 (60–71) 闪电伤害、+31–33 敏捷、14–16% 攻速、投射物技能等级 +1。 |
| 12 | 组 2 副手 · **單挑法杖**（Dueling Wand） | 需求 61 级 / 108 智慧。赋予 **法術回音**（Spellslinger）。词缀找 **41–55% 曝曬效果提高**、**19–25% 詛咒效果提高**，用于放大组 2 **寒霜爆**与**元素要害**的减抗收益。+4 冰霜法术技能等级为可选词缀。 |

### 药剂、6 护符与 5 颗珠宝

| 物品（繁中／英文） | 配置 |
| :--- | :--- |
| **終極生命藥劑**（Ultimate Life Flask） | 优先 28–30% 恢复立即生效与击杀充能。 |
| **終極魔力藥劑**（Ultimate Mana Flask） | 优先恢复量与最大充能。 |
| **解凍護符**（Thawing Charm） | 冻结相关护符。 |
| **斧頭之隕**（The Fall of the Axe） | 传奇 **白銀護符**（Silver Charm），受缓速时提供 **猛攻**（Onslaught）。 |
| **岩石護符**（Stone Charm） | 低血版样装护符。 |
| **白銀護符**（Silver Charm） | 普通护符。 |
| **萌芽希望**（Nascent Hope） | 传奇 **解凍護符**（Thawing Charm）。 |
| **貝伊拉的悲痛**（Beira's Anguish） | 传奇 **滅火護符**（Dousing Charm），配合 **務實主義**自动点燃毒气。 |
| **水井之心**（Heart of the Well） | 亵渎词缀可选额外火焰伤害、额外闪电伤害、技能速度。 |
| **綠寶石**（Emerald） | 用 **增幅液態憂鬱**洗击中致盲，启动 **偷取視覺**。 |
| **紅寶石**（Ruby） | 攻击伤害、存在范围、暴击伤害加成。用 **增幅液態憂鬱**洗击中削弱，需同时镶嵌 **綠寶石**与 **藍寶石**。 |
| **蒼白君主的號令**（Pale Sovereign's Demand） | 选中阶狂怒亲和（moderate berserk affinity）。 |
| **藍寶石**（Sapphire） | 百分比最大 ES、元素伤害、暴击伤害加成、魔力回复。 |

**儀式通道**（Rite of Passage）与 **信仰棱鏡**（Prism of Belief）仍可按预算选配。表中五珠宝为新版样装。

### 11 技能与辅助连法

**辅助容量**　力 60 / 敏 40 / 智 70　　**精魂预算**　240

**元素匯流**必连 **阿茲里的共融**。其他血脉与特殊辅助按预算选配。

| 技能（繁中／英文） | 武器组、等级与精魂 | 辅助连法（按原帖逐行顺序） |
| :--- | :--- | :--- |
| **毒氣箭矢**（Gas Arrow） | 组 1 · 20 级 | **元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II）<br>**火焰專精**（Fire Mastery）<br>**處刑 III**（Execute III）<br>**沃拉娜的圍攻**（Vorana's Siege） |
| **燃焰漩渦**（Blazing Vortex） | 组 2 · 弓赋予 · 20 级 | **多重射擊 II**（Multishot II）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**耐久 II**（Durability II）<br>**集中範圍**（Concentrated Area）<br>**疾速攻擊 II**（Rapid Attacks II） |
| **幻影投射**（Projected Mirage） | 组 1 · 19 级 · 精魂 60 | **毒氣箭矢**（Gas Arrow）〔插槽主动技能〕<br>**集中範圍**（Concentrated Area）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II） |
| **卡迪根的巨作**（Cadigan's Masterwork） | 昇華赋予 · 20 级 | 无辅助 |
| **卡爾葛之痕**（Remnants of Kalguur） | 常驻 · 20 级 · 标价 30，熔爐减为 0 | **極惡打擊 II**（Direstrike II）<br>**藥草學 II**（Herbalism II）<br>**她的宣告**（Her Declaration）<br>**神使之心**（Seraph's Heart）<br>**冷靜**（Cool Headed） |
| **元素匯流**（Elemental Conflux） | 常驻 · 16 级 · 精魂 60 | **阿茲里的共融**（Atziri's Communion） **必连**<br>**極惡打擊 I**（Direstrike I）<br>**火焰專精**（Fire Mastery）<br>**清晰 II**（Clarity II） |
| **魔力痕跡**（Mana Remnants） | 常驻，可按精魂启用 · 14 级 · 精魂 30 | **卡塔爾的恢復**（Khatal's Rejuvenation）<br>**豐沛痕跡 II**（Abundant Remnants II）<br>**和諧殘跡 II**（Harmonic Remnants II）<br>**痕跡強度**（Remnant Potency）〔原帖此处未标阶〕 |
| **鬼魂之舞**（Ghost Dance） | 常驻 · 19 级 · 精魂 30 | **冷卻時間恢復 I**（Cooldown Recovery I） |
| **風魔舞者**（Wind Dancer） | 常驻 · 19 级 · 精魂 30 | **擊退**（Knockback） |
| **元素要害**（Elemental Weakness） | 组 2 · 降抗 · 19 级 | **效率 II**（Efficiency II）<br>**延長持續時間 II**（Prolonged Duration II）<br>**強效詛咒**（Heightened Curse）<br>**詛咒地面**（Cursed Ground）<br>**卡莉莎的漸強**（Kalisa's Crescendo） |
| **寒霜爆**（Frost Bomb） | 组 2 · 曝晒 · 19 级 | **強力曝曬**（Potent Exposure）<br>**延長持續時間 II**（Prolonged Duration II）<br>**範圍擴大 II**（Magnified Area II） |

### 天赋树与 32 项显著／基石天赋

**主干剩余 3/123 · 组 1：23/24（剩余 1/24） · 组 2：20/24（剩余 4/24） · 昇華 8/8。**

![毒氣箭矢 · Uber endgame 终极低血版天赋树](images/gas_arrow/tree_04_uber_endgame.png)

[直达 Mobalytics Uber endgame 终极低血版交互式天赋树](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2Cde6aefa8-6928-4cf3-9254-5f8cac7f954d#75cf26c0-6265-471c-a774-585df2322790-passive-tree-3)

1. **靈巧雙手**（Nimble Hands），敏捷与智慧各 +5，技能速度提高 8%。
2. **正念覺察**（Mindful Awareness），闪避与能量护盾各提高 24%。
3. **影行**（Shadewalk），敏捷与智慧各 +5，魔力回复率提高 15%，移速提高 4%。
4. **審慎計畫**（Careful Planning），技能速度提高 5%，冷却恢复速度提高 15%。
5. **欺詐面具**（Subterfuge Mask），头盔每 1 点装备能量护盾提供 1 点闪避。
6. **敏捷演替**（Agile Succession），攻速提高 6%；近期击中过敌人时，闪避提高 30%。
7. **逃逸速度**（Escape Velocity），闪避提高 30%；移速提高 3%。
8. **催化**（Catalysis），元素攻击伤害提高 20%，承受的物理击中伤害中 5% 转为一种随机元素伤害。
9. **加速**（Acceleration），技能速度提高 6%，移速提高 3%。
10. **狙擊手**（Sniper），箭矢随飞行距离获得暴击伤害加成，7 米时最高 50%。
11. **一箭穿心**（Pierce the Heart），箭矢额外穿透 1 个目标。
12. **羽毛箭羽**（Feathered Fletching），投射物速度的提高与降低同样作用于弓伤害。
13. **駕馭元素**（Harness the Elements），敌人身上每有一种元素异常，伤害提高 20%。
14. **干擾目標**（Distracted Target），对致盲敌人的击中伤害提高 20%；伏击技能伤害提高 20%。
15. **狂亂揮擊**（Frantic Swings），被你致盲的敌人暴击率降低 30%；致盲效果提高 20%。
16. **換腦化學**（Altered Brain Chemistry），魔力药剂的魔力恢复量提高 40%；过去 8 秒用过魔力药剂时，魔力恢复率提高 10%。
17. **風箏高手**（Kite Runner），投射物速度和伤害各提高 15%，移速提高 3%。
18. **光譜守護**（Spectral Ward），胸甲每 12 点装备闪避提供 1 点最大能量护盾。
19. **狂亂延伸**（Frantic Reach），攻击范围提高 15%，命中率降低 20%。
20. **謹慎施法**（Conservative Casting），魔力回复率提高 20%，魔力消耗效率提高 15%。
21. **閃閃發光**（Shimmering），能量护盾充能开始速度加快 10%；近期未被击中时闪避提高 20%，拥有能量护盾时移速提高 3%。
22. **無形**（Immaterial），拥有能量护盾时闪避提高 30%；过去 2 秒内开始能量护盾充能时，闪避提高 50%。
23. **眩旋橫掃**（Dizzying Sweep），武器组 1；攻击范围伤害提高 20%，攻击范围提高 10%。
24. **致盲打擊**（Blinding Strike），武器组 1；攻击伤害提高 20%，致盲效果和晕眩累积各提高 10%。
25. **十重打擊**（Tenfold Attacks），武器组 1；力量 +10，攻速提高 4%；近期击中过敌人时，攻速再提高 6%。
26. **連續攻擊**（Concussive Attack），武器组 1；攻击伤害提高 25%，晕眩累积提高 15%。
27. **混亂攻擊**（Disorientation），武器组 1；对致盲敌人的击中伤害提高 25%；致盲效果提高 25%。
28. **癱瘓打擊**（Maiming Strike），武器组 1；攻击伤害提高 25%，击中时有 25% 几率瘫痪。
29. **殺手本能**（Killer Instinct），武器组 1；满血时攻击伤害提高 40%，低血时提高 60%。
30. **剝離防禦**（Stripped Defences），武器组 2；曝晒额外降低 5% 抗性。
31. **過度曝曬**（Overexposure），武器组 2；曝晒效果提高 40%。
32. **秘能箭術**（Arcane Archery），基石天赋。持弓时可在副手装备法杖，装备法杖提供的加成降低 50%。

## 七、Aspirational 毕业镜子级版

[查看 Mobalytics Aspirational 配置](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2Cec67b038-4464-44a0-99ba-aeb5baa07388)

最高造价配置，按第一节购买顺序逐步成型。**符文探求者之喚**的源稿标为五孔全插，明细只列出四颗符文，第五孔的配置待核。

### 装备与词缀

| 顺序 | 部位与底材 | 重点词缀与符文 |
| :--- | :--- | :--- |
| 1 | 组 1 主手 · **狂戰者之弓**（Warmonger Bow） | 两颗 20% 物伤符文，+1 后缀词缀上限。附加物理伤害、170–179% 物理伤害、75–79% 复合物伤、12–18% 攻速、57–66% 暴击、175–200% 额外投射物超越几率、投射物技能等级 +4。 |
| 2 | 组 1 副手 · **符文探求者之喚**（Runeseeker's Call） | **符文尖叉**（Runic Fork），5 孔且镶嵌符文效果提高 100%，自带 7% 伤害作为额外全元素伤害。样装明列 1 颗 **完美暴風符文**（Perfect Storm Rune，18% 额外闪电伤害）和 3 颗 **完美冰川符文**（Perfect Glacial Rune，每颗 18% 额外冰霜伤害）。 |
| 3 | 组 2 主手 · **希望之火**（The Flame of Hope） | 5% 攻速符文。 |
| 4 | 组 2 副手 · **單挑法杖**（Dueling Wand） | 赋予 **法術回音**（Spellslinger）。法术技能等级 +1、闪电法术技能等级 +4、22–24% 额外火伤、19–25% 诅咒效果、41–55% 曝晒效果、40–49% 法术暴击。 |
| 5 | 左戒 · **卡蘭德之觸**（Kalandra's Touch） | 搭配右侧的 **金光戒指**。 |
| 6 | 右戒 · **金光戒指**（Gold Ring） | 攻击附加火焰与闪电伤害、稀有度、火抗与闪抗。 |
| 7 | 项链 · **帝金護身符**（Gold Amulet） | 涂油 **澤洛克之贈**（Zarokh's Gift）。20–30% 护甲／闪避／ES、43–46 精魂、投射物技能等级 +3、稀有度、冰抗。 |
| 8 | 头盔 · **先祖頭冠**（Ancestral Tiara） | 样装 358 ES。**傳承．灰製**（Legacy of Greymake）提供 +50 全属性，**斯卡沃的侵蝕符文**（Saqawal's Rune of Erosion）提供 +25% 曝晒效果。 |
| 9 | 胸甲 · **務實主義**（Pragmatism） | 12% 稀有度符文与 22% 火抗符文。 |
| 10 | 手套 · 符文锻造 **牢固裹手**（Runeforged Secured Wraps） | 装备上每插 1 颗符文，获得 1% 伤害作为额外随机元素伤害。36–40% 投射物速度、+2 投射物、火焰与闪电点伤、火抗、混沌抗、稀有度。 |
| 11 | 腰带 · **獵首**（Headhunter） | 腐化样装。 |
| 12 | 鞋 · **絲克瑪便鞋**（Sekhema Sandals） | Q21、20% 防御符文、5% 移速符文。35% 移速、混沌抗、冰抗、稀有度。 |

### 药剂、6 护符与 5 颗珠宝

| 物品（繁中／英文） | 配置 |
| :--- | :--- |
| **終極生命藥劑**（Ultimate Life Flask） | 优先 28–30% 恢复立即生效与击杀充能。 |
| **終極魔力藥劑**（Ultimate Mana Flask） | 优先恢复量与最大充能。 |
| **解凍護符**（Thawing Charm） | 冻结相关护符。 |
| **貝伊拉的悲痛**（Beira's Anguish） | 传奇 **滅火護符**（Dousing Charm），配合 **務實主義**自动点燃毒气。 |
| **儀式通道**（Rite of Passage） | 传奇 **黃金護符**（Golden Charm），15% 稀有度，使用时由阿兹莫里的灵体附身 10–20 秒。 |
| **斧頭之隕**（The Fall of the Axe） | 传奇 **白銀護符**（Silver Charm），受缓速时提供 **猛攻**（Onslaught）。 |
| **萌芽希望**（Nascent Hope） | 传奇 **解凍護符**（Thawing Charm）。 |
| **白銀護符**（Silver Charm） | 普通护符。 |
| **水井之心**（Heart of the Well） | 亵渎词缀可选额外火焰伤害、额外闪电伤害、技能速度。 |
| **信仰棱鏡**（Prism of Belief） | 腐化，按主输出技能选随机技能等级 +1–3。 |
| **紅寶石**（Ruby） | 攻击伤害、存在范围、暴击伤害加成。用 **增幅液態憂鬱**洗击中削弱，需同时镶嵌 **綠寶石**与 **藍寶石**。 |
| **蒼白君主的號令**（Pale Sovereign's Demand） | 选中阶狂怒亲和（moderate berserk affinity）。 |
| **藍寶石**（Sapphire） | 样装词缀要求同时镶嵌 **紅寶石**和 **綠寶石**，满足条件后击中施加元素曝晒。 |

> [!WARNING]
> 样装的五颗珠宝未列 **綠寶石**。按这五颗装配时，红宝石的击中削弱、蓝宝石的击中元素曝晒均缺绿宝石条件，也缺少前述用来启动 **偷取視覺**的击中致盲来源。若要用这套三珠宝联动，可将 **信仰棱鏡**换成击中致盲 **綠寶石**。

### 10 技能与辅助连法

**辅助容量**　力 65 / 敏 50 / 智 80　　**精魂预算**　240

**毒氣箭矢**连 **達拉的渴望**（Dialla's Desire）。将低血档的 **卡迪根的巨作**、**風魔舞者**、**魔力痕跡**移出技能栏，使用 **冰霜之捷**与 **閃電之捷**清图。

| 技能（繁中／英文） | 武器组、等级与精魂 | 辅助连法（按原帖逐行顺序） |
| :--- | :--- | :--- |
| **毒氣箭矢**（Gas Arrow） | 组 1 · 20 级 | **元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II）<br>**處刑 III**（Execute III）<br>**達拉的渴望**（Dialla's Desire）<br>**沃拉娜的圍攻**（Vorana's Siege） |
| **燃焰漩渦**（Blazing Vortex） | 组 2 · 弓赋予 · 20 级 | **疾速攻擊 II**（Rapid Attacks II）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**耐久 II**（Durability II）<br>**集中範圍**（Concentrated Area）<br>**沉重投射物 II**（Heavy Projectiles II） |
| **寒霜爆**（Frost Bomb） | 组 2 · 19 级 · 曝晒 | **強力曝曬**（Potent Exposure）<br>**延長持續時間 II**（Prolonged Duration II）<br>**範圍擴大 II**（Magnified Area II） |
| **元素要害**（Elemental Weakness） | 组 2 · 19 级 · 降抗 | **效率 II**（Efficiency II）<br>**延長持續時間 II**（Prolonged Duration II）<br>**強效詛咒**（Heightened Curse）<br>**詛咒地面**（Cursed Ground）<br>**卡莉莎的漸強**（Kalisa's Crescendo） |
| **幻影投射**（Projected Mirage） | 组 1 · 19 级 · 精魂 60 | **毒氣箭矢**（Gas Arrow）〔插槽主动技能〕<br>**集中範圍**（Concentrated Area）<br>**冷卻時間恢復 II**（Cooldown Recovery II）<br>**元素武裝 II**（Elemental Armament II）<br>**沉重投射物 II**（Heavy Projectiles II） |
| **卡爾葛之痕**（Remnants of Kalguur） | 20 级 · 标价 30，熔爐减为 0 | **極惡打擊 II**（Direstrike II）<br>**卡塔爾的恢復**（Khatal's Rejuvenation）<br>**她的宣告**（Her Declaration）<br>**神使之心**（Seraph's Heart）<br>**冷靜**（Cool Headed） |
| **元素匯流**（Elemental Conflux） | 16 级 · 精魂 60 | **阿茲里的共融**（Atziri's Communion） **必连**<br>**極惡打擊 I**（Direstrike I）<br>**火焰專精**（Fire Mastery）<br>**清晰 II**（Clarity II） |
| **鬼魂之舞**（Ghost Dance） | 19 级 · 精魂 30 | **冷卻時間恢復 II**（Cooldown Recovery II） |
| **冰霜之捷**（Herald of Ice） | 19 级 · 精魂 30 | **範圍擴大 II**（Magnified Area II）<br>**處刑 III**（Execute III）<br>**元素武裝 II**（Elemental Armament II）<br>**遠程射擊 II**（Longshot II）<br>**活躍閃電 II**（Living Lightning II） |
| **閃電之捷**（Herald of Thunder） | 19 级 · 精魂 30 | **元素武裝 II**（Elemental Armament II）<br>**元素專注**（Elemental Focus）<br>**處刑 III**（Execute III）<br>**集中範圍**（Concentrated Area）<br>**遠程射擊 II**（Longshot II） |

### 天赋树与 32 项显著／基石天赋

**主干剩余 1/123 · 组 1：23/24（剩余 1/24） · 组 2：22/24（剩余 2/24） · 昇華 8/8。**

![毒氣箭矢 · Aspirational 毕业镜子级版天赋树](images/gas_arrow/tree_05_aspirational.png)

[直达 Mobalytics Aspirational 毕业镜子级版交互式天赋树](https://mobalytics.gg/poe-2/builds/gas-arrow-shadow?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2Cec67b038-4464-44a0-99ba-aeb5baa07388#94a39b6d-e1b5-4a3d-9845-77fb8b67c1cc-passive-tree-4)

1. **靈巧雙手**（Nimble Hands），敏捷与智慧各 +5，技能速度提高 8%。
2. **正念覺察**（Mindful Awareness），闪避与能量护盾各提高 24%。
3. **影行**（Shadewalk），敏捷与智慧各 +5，魔力回复率提高 15%，移速提高 4%。
4. **審慎計畫**（Careful Planning），技能速度提高 5%，冷却恢复速度提高 15%。
5. **欺詐面具**（Subterfuge Mask），头盔每 1 点装备能量护盾提供 1 点闪避。
6. **駕馭元素**（Harness the Elements），敌人身上每有一种元素异常，伤害提高 20%。
7. **逃逸速度**（Escape Velocity），闪避提高 30%；移速提高 3%。
8. **催化**（Catalysis），元素攻击伤害提高 20%，承受的物理击中伤害中 5% 转为一种随机元素伤害。
9. **加速**（Acceleration），技能速度提高 6%，移速提高 3%。
10. **狙擊手**（Sniper），箭矢随飞行距离获得暴击伤害加成，7 米时最高 50%。
11. **一箭穿心**（Pierce the Heart），箭矢额外穿透 1 个目标。
12. **羽毛箭羽**（Feathered Fletching），投射物速度的提高与降低同样作用于弓伤害。
13. **秘能箭術**（Arcane Archery），基石天赋。持弓时可在副手装备法杖，装备法杖提供的加成降低 50%。
14. **敏捷演替**（Agile Succession），攻速提高 6%；近期击中过敌人时，闪避提高 30%。
15. **干擾目標**（Distracted Target），对致盲敌人的击中伤害提高 20%；伏击技能伤害提高 20%。
16. **狂亂揮擊**（Frantic Swings），被你致盲的敌人暴击率降低 30%；致盲效果提高 20%。
17. **換腦化學**（Altered Brain Chemistry），魔力药剂的魔力恢复量提高 40%；过去 8 秒用过魔力药剂时，魔力恢复率提高 10%。
18. **風箏高手**（Kite Runner），投射物速度和伤害各提高 15%，移速提高 3%。
19. **光譜守護**（Spectral Ward），胸甲每 12 点装备闪避提供 1 点最大能量护盾。
20. **狂亂延伸**（Frantic Reach），攻击范围提高 15%，命中率降低 20%。
21. **謹慎施法**（Conservative Casting），魔力回复率提高 20%，魔力消耗效率提高 15%。
22. **閃閃發光**（Shimmering），能量护盾充能开始速度加快 10%；近期未被击中时闪避提高 20%，拥有能量护盾时移速提高 3%。
23. **無形**（Immaterial），拥有能量护盾时闪避提高 30%；过去 2 秒内开始能量护盾充能时，闪避提高 50%。
24. **眩旋橫掃**（Dizzying Sweep），武器组 1；攻击范围伤害提高 20%，攻击范围提高 10%。
25. **致盲打擊**（Blinding Strike），武器组 1；攻击伤害提高 20%，致盲效果和晕眩累积各提高 10%。
26. **十重打擊**（Tenfold Attacks），武器组 1；力量 +10，攻速提高 4%；近期击中过敌人时，攻速再提高 6%。
27. **連續攻擊**（Concussive Attack），武器组 1；攻击伤害提高 25%，晕眩累积提高 15%。
28. **混亂攻擊**（Disorientation），武器组 1；对致盲敌人的击中伤害提高 25%；致盲效果提高 25%。
29. **癱瘓打擊**（Maiming Strike），武器组 1；攻击伤害提高 25%，击中时有 25% 几率瘫痪。
30. **殺手本能**（Killer Instinct），武器组 1；满血时攻击伤害提高 40%，低血时提高 60%。
31. **剝離防禦**（Stripped Defences），武器组 2；曝晒额外降低 5% 抗性。
32. **過度曝曬**（Overexposure），武器组 2；曝晒效果提高 40%。

## 八、剧情永久奖励

五阶共用下列 Act 2–4 选择。其余永久奖励及额外武器组天赋点见[陷阱开荒篇](index.html)。

| 章节 | 地图与任务 | Fubgun 推荐奖励 |
| :--- | :--- | :--- |
| Act 2 | **泰坦之谷**（Valley of the Titans）· 聖物祭壇（Medallion） | 护符充能获取提高 30%，或 +1 护符栏位，按现有栏位选。 |
| Act 3 | **劇毒墓穴**（The Venom Crypts）· **屍蛇毒液**（Venom Draught） | 晕眩门槛提高 25%。 |
| Act 4 | **瓦卡帕努島**（Whakapanu Island）· **大白鯊**（Great White One） | 全域护甲、闪避与能量护盾提高 30%。 |
| Act 4 | **棄置監獄**（Abandoned Prison）· **正義女神**（Goddess of Justice） | 药剂提供的生命恢复提高 30%。 |
| Act 4 | **亡者之殿**（Halls of the Dead）· **塔赫亞的考驗**（Tawhoa's） | +5% 闪电抗性。 |
| Act 4 | **亡者之殿**（Halls of the Dead）· **塔薩里奧的考驗**（Tasalio's） | +5% 冰冷抗性。 |
| Act 4 | **亡者之殿**（Halls of the Dead）· **拿馬乎的考驗**（Ngamahu's） | +5% 火焰抗性。 |
| Act 4 | **亡者之殿**（Halls of the Dead）· **部落秘藥**（Tribal Medicine） | 原帖标为两项选择。仓库开荒篇记录了全域护甲、闪避与能量护盾提高 30% 的选项。 |

## 九、繁中／英文术语速查

| 类别 | 繁中名称 | 英文原名 |
| :--- | :--- | :--- |
| 装备与通货 | 狂戰者之弓 | [Warmonger Bow](https://poe2db.tw/tw/Warmonger_Bow) |
| 装备与通货 | 務實主義 聖賢重鎧 | [Pragmatism](https://poe2db.tw/tw/Pragmatism) |
| 装备与通货 | 聖賢重鎧 | [Maji Platemail](https://poe2db.tw/tw/Maji_Platemail) |
| 装备与通货 | 獵首 重革腰帶 | [Headhunter](https://poe2db.tw/tw/Headhunter) |
| 装备与通货 | 重革腰帶 | [Heavy Belt](https://poe2db.tw/tw/Heavy_Belt) |
| 装备与通货 | 絲克瑪便鞋 | [Sekhema Sandals](https://poe2db.tw/tw/Sekhema_Sandals) |
| 装备与通货 | 先祖頭冠 | [Ancestral Tiara](https://poe2db.tw/tw/Ancestral_Tiara) |
| 装备与通货 | 黃玉戒指 | [Topaz Ring](https://poe2db.tw/tw/Topaz_Ring) |
| 装备与通货 | 紫晶戒指 | [Amethyst Ring](https://poe2db.tw/tw/Amethyst_Ring) |
| 装备与通货 | 日耀項鍊 | [Solar Amulet](https://poe2db.tw/tw/Solar_Amulet) |
| 装备与通货 | 宏偉護腕 | [Grand Bracers](https://poe2db.tw/tw/Grand_Bracers) |
| 装备与通货 | 儀式通道 黃金護符 | [Rite of Passage](https://poe2db.tw/tw/Rite_of_Passage) |
| 装备与通货 | 黃金護符 | [Golden Charm](https://poe2db.tw/tw/Golden_Charm) |
| 装备与通货 | 貝伊拉的悲痛 滅火護符 | [Beira's Anguish](https://poe2db.tw/tw/Beiras_Anguish) |
| 装备与通货 | 萌芽希望 解凍護符 | [Nascent Hope](https://poe2db.tw/tw/Nascent_Hope) |
| 装备与通货 | 卡迪羅的詭計 灌注箭袋 | [Cadiro's Gambit](https://poe2db.tw/tw/Cadiros_Gambit) |
| 装备与通货 | 水井之心 鑽石 | [Heart of the Well](https://poe2db.tw/tw/Heart_of_the_Well) |
| 装备与通货 | 信仰棱鏡 鑽石 | [Prism of Belief](https://poe2db.tw/tw/Prism_of_Belief) |
| 装备与通货 | 蒼白君主的號令 鑽石 | [Pale Sovereign's Demand](https://poe2db.tw/tw/Pale_Sovereigns_Demand) |
| 装备与通货 | 增幅液態憂鬱 | [Potent Liquid Melancholy](https://poe2db.tw/tw/Potent_Liquid_Melancholy) |
| 装备与通货 | 希望之火 部落弓 | The Flame of Hope |
| 装备与通货 | 憤怒的誕生 岩石脛甲 | Birth of Fury |
| 装备与通货 | 穿心 穿透箭袋 | Drillneck |
| 装备与通货 | 砥鋒匕首 | Honed Dagger |
| 装备与通货 | 灌注箭袋 | Primed Quiver |
| 装备与通货 | 解凍護符 | Thawing Charm |
| 装备与通货 | 滅火護符 | Dousing Charm |
| 装备与通货 | 白銀護符 | Silver Charm |
| 装备与通货 | 斧頭之隕 白銀護符 | The Fall of the Axe |
| 装备与通货 | 綠寶石 | Emerald |
| 装备与通货 | 紅寶石 | Ruby |
| 装备与通货 | 藍寶石 | Sapphire |
| 装备与通货 | 完美熔劑 | Perfect Flux |
| 装备与通货 | 恆星項鍊 | Stellar Amulet |
| 装备与通货 | 卡蘭德之觸 戒指 | [Kalandra's Touch](https://poe2db.tw/tw/Kalandras_Touch) |
| 装备与通货 | 金光戒指 | [Gold Ring](https://poe2db.tw/tw/Gold_Ring) |
| 装备与通货 | 帝金護身符 | [Gold Amulet](https://poe2db.tw/tw/Gold_Amulet) |
| 装备与通货 | 岩石護符 | [Stone Charm](https://poe2db.tw/tw/Stone_Charm) |
| 装备与通货 | 牢固裹手 | [Secured Wraps](https://poe2db.tw/tw/Secured_Wraps) |
| 装备与通货 | 斯卡沃的侵蝕符文 | [Saqawal's Rune of Erosion](https://poe2db.tw/tw/Saqawals_Rune_of_Erosion) |
| 装备与通货 | 傳承．灰製 | [Legacy of Greymake](https://poe2db.tw/tw/Legacy_of_Greymake) |
| 技能 | 冰霜之捷 | Herald of Ice |
| 技能 | 閃電之捷 | Herald of Thunder |
| 技能 | 元素匯流 | [Elemental Conflux](https://poe2db.tw/tw/Elemental_Conflux) |
| 技能 | 毒氣箭矢 | Gas Arrow |
| 技能 | 燃焰漩渦 | Blazing Vortex |
| 技能 | 幻影投射 | Projected Mirage |
| 技能 | 卡爾葛之痕 | Remnants of Kalguur |
| 技能 | 寒霜爆 | Frost Bomb |
| 技能 | 元素要害 | Elemental Weakness |
| 技能 | 風魔舞者 | Wind Dancer |
| 技能 | 鬼魂之舞 | Ghost Dance |
| 技能 | 暗影斗篷 | Shroud |
| 技能 | 魔力痕跡 | Mana Remnants |
| 技能 | 卡迪根的巨作 | Cadigan's Masterwork |
| 技能 | 火焰行者 | Flamewalker |
| 辅助 | 達拉的渴望 | [Dialla's Desire](https://poe2db.tw/tw/Diallas_Desire) |
| 辅助 | 元素專注 | Elemental Focus |
| 辅助 | 活躍閃電 II | Living Lightning II |
| 辅助 | 詛咒地面 | [Cursed Ground](https://poe2db.tw/tw/Cursed_Ground) |
| 辅助 | 沃拉娜的圍攻 | [Vorana's Siege](https://poe2db.tw/tw/Voranas_Siege) |
| 辅助 | 她的宣告 | [Her Declaration](https://poe2db.tw/tw/Her_Declaration) |
| 辅助 | 處刑 III | [Execute III](https://poe2db.tw/tw/Execute_III) |
| 辅助 | 極惡打擊 I | [Direstrike I](https://poe2db.tw/tw/Direstrike_I) |
| 辅助 | 極惡打擊 II | [Direstrike II](https://poe2db.tw/tw/Direstrike_II) |
| 辅助 | 神使之心 | [Seraph's Heart](https://poe2db.tw/tw/Seraphs_Heart) |
| 辅助 | 阿茲里的共融 | [Atziri's Communion](https://poe2db.tw/tw/Atziris_Communion) |
| 辅助 | 卡莉莎的漸強 | [Kalisa's Crescendo](https://poe2db.tw/tw/Kalisas_Crescendo) |
| 辅助 | 火焰同調 | Fire Attunement |
| 辅助 | 元素武裝 II | Elemental Armament II |
| 辅助 | 沉重投射物 II | Heavy Projectiles II |
| 辅助 | 火焰專精 | Fire Mastery |
| 辅助 | 近身戰 II | Close Combat II |
| 辅助 | 遠程射擊 II | Longshot II |
| 辅助 | 多重射擊 II | Multishot II |
| 辅助 | 冷卻時間恢復 I | Cooldown Recovery I |
| 辅助 | 冷卻時間恢復 II | Cooldown Recovery II |
| 辅助 | 集中範圍 | Concentrated Area |
| 辅助 | 耐久 II | Durability II |
| 辅助 | 疾速攻擊 II | Rapid Attacks II |
| 辅助 | 精準 II | Precision II |
| 辅助 | 藥草學 II | Herbalism II |
| 辅助 | 活力 II | Vitality II |
| 辅助 | 清晰 II | Clarity II |
| 辅助 | 冷靜 | Cool Headed |
| 辅助 | 強力曝曬 | Potent Exposure |
| 辅助 | 延長持續時間 II | Prolonged Duration II |
| 辅助 | 範圍擴大 II | Magnified Area II |
| 辅助 | 效率 II | Efficiency II |
| 辅助 | 強效詛咒 | Heightened Curse |
| 辅助 | 擊退 | Knockback |
| 辅助 | 盛怒 III | Rage III |
| 辅助 | 隱匿 | Conceal |
| 辅助 | 豐沛痕跡 II | Abundant Remnants II |
| 辅助 | 和諧殘跡 II | Harmonic Remnants II |
| 辅助 | 痕跡強度 | Remnant Potency I |
| 辅助 | 痕跡強度 | Remnant Potency |
| 辅助 | 卡塔爾的恢復 | Khatal's Rejuvenation |
| 昇華 | 偷取視覺 | [Stolen Sight](https://poe2db.tw/tw/Stolen_Sight) |
| 昇華 | 專業規劃 | Expert Planning |
| 昇華 | 目標：卡迪根的熔爐 | Target: Cadigan's Forge |
| 昇華 | 宏偉劫盜 | The Grand Heist |
| 天赋与涂油 | 羽毛箭羽 | [Feathered Fletching](https://poe2db.tw/tw/Feathered_Fletching) |
| 天赋与涂油 | 干擾目標 | [Distracted Target](https://poe2db.tw/tw/Distracted_Target) |
| 天赋与涂油 | 混亂攻擊 | [Disorientation](https://poe2db.tw/tw/Disorientation) |
| 天赋与涂油 | 換腦化學 | [Altered Brain Chemistry](https://poe2db.tw/tw/Altered_Brain_Chemistry) |
| 天赋与涂油 | 狂亂揮擊 | [Frantic Swings](https://poe2db.tw/tw/Frantic_Swings) |
| 天赋与涂油 | 澤洛克之贈 | [Zarokh's Gift](https://poe2db.tw/tw/Zarokhs_Gift) |
| 天赋与涂油 | 逃逸速度 | Escape Velocity |
| 天赋与涂油 | 暴烈衝擊 | Explosive Impact |
| 天赋与涂油 | 磨礪之刃 | Honed Blade |
| 天赋与涂油 | 火之化身 | Avatar of Fire |
| 机制 | 擊中致盲 | Blind on Hit |
| 机制 | 削弱 | Debilitate |
| 天赋与涂油 | 秘能箭術 | [Arcane Archery](https://poe2db.tw/tw/Arcane_Archery) |
| 装备与通货 | 符文探求者之喚（符文尖叉） | [Runeseeker's Call](https://poe2db.tw/tw/Runeseekers_Call) ([Runic Fork](https://poe2db.tw/tw/Runic_Fork)) |
| 技能 | 群星回應 | [The Stars Answer](https://poe2db.tw/tw/The_Stars_Answer) |
| 装备与通货 | 單挑法杖 | [Dueling Wand](https://poe2db.tw/tw/Dueling_Wand) |
| 技能 | 法術回音 | [Spellslinger](https://poe2db.tw/tw/Spellslinger) |
| 装备与通货 | 完美冰川符文 | [Perfect Glacial Rune](https://poe2db.tw/tw/Perfect_Glacial_Rune) |
| 装备与通货 | 完美暴風符文 | [Perfect Storm Rune](https://poe2db.tw/tw/Perfect_Storm_Rune) |
| 装备与通货 | 高階冰川符文 | [Greater Glacial Rune](https://poe2db.tw/tw/Greater_Glacial_Rune) |
| 装备与通货 | 費爾羅的追擊符文 | [Farrul's Rune of the Chase](https://poe2db.tw/tw/Farruls_Rune_of_the_Chase) |
