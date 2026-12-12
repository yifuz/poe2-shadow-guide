# Fubgun《流放之路 2》1.0 暗影开荒完整攻略（简中正文 · 繁中游戏术语）

> [!IMPORTANT]
> **版本与最新同步说明（同步日期：2026-12-12）**
> - **适用版本**：*Path of Exile 2* 1.0（Conquerors of Wraeclast）
> - **职业 / 昇華**：**暗影刺客**（Shadow） → **潛伏者**（Infiltrator）
> - **原帖来源**：[Fubgun Mobalytics 暗影开荒攻略](https://mobalytics.gg/poe-2/builds/shadow-league-starter-leveling-guide)（2026-12-12 已全面补全完整天赋树、昇華点法、开荒过滤与商店正则，全部占位符已移除）
> - **终局转型直达**：[Fubgun Shadow Endgame Build Guide](https://mobalytics.gg/poe-2/builds/fubgun-shadow-endgame-build-guide)（剧情通关后直接切换）
> - **开荒过滤器（点击 Follow 订阅）**：[Fubgun 1.0 Leveling Filter](https://www.pathofexile.com/item-filter/LNrnWKcB)

---

## 一、开荒核心思路与快捷工具

Fubgun 在 1.0 版本明确建议：**暗影开荒不要直接拿匕首硬砍，优先走「陷阱流」平推剧情**；52 级后提供两条完整路线任选——偏物理穿刺感电的 **群集陷阱**（Cluster）流，或延续碎冰引爆手感的 **震盪陷阱**（Concussive）流，通完剧情后再切换上面的终局构筑。

```mermaid
flowchart LR
    A["Lv 1–5"] --> B["Lv 6–14"] --> C["Lv 15–30"] --> D["Lv 31–51"] --> E["Lv 52+ 双路线"]
```

> [!TIP]
> **全阶段必须牢记的一条铁律**：**武器组 2（副手）一定要常备一把匕首**（如 **巫婆小刀** / Crone Knife）！这样无论主手拿着什么陷阱武器，都能随时施放 **暗影斗篷**（Shroud）——它不仅是最强位移技，**每次使用还能直接返还 1 层陷阱冷却充能，且击杀任意敌人立刻刷新自身冷却**。

### 1. 商店正则（Vendor Regex，一键复制）

每次升 1–2 级回城逛商人时，直接把下面这串正则粘进商店搜索框，就能自动高亮好底子匕首、陷阱武器、移速鞋、点伤装和高抗性防具（*注：繁中客户端若需按中文字段搜索，可结合下方装备词缀表手动扫移速鞋、点伤手套和 `%物理傷害` 陷阱*）：

```regex
"(Glass Shank|Crone Knife|Simple Dagger|ss: (Traps|Amulets|Rings|Belts|Helmets|Gloves|Boots|Body Armours))" "ss: (Amulets|Rings|Belts)|movement|all Trap Skill|adds.*[edgl] damage|(1\d|[4-9])\d%.*phy|[2-4]\d% to.*res"
```

---

## 二、装备、武器、药剂与通货规划

开荒期**不要为了凑满抗性牺牲输出与移速**，按下面这套节奏走最省心：

### 1. 关键武器升级节点（最重要！）

| 等级节点 | 目标动作 | 核心要点 |
| :--- | :--- | :--- |
| **1–5 级** | 拿到 **黏土陷阱**（Clay Trap）并过渡到 5 级武器 | 进 **赤谷**（Red Vale）打 **鏽王**（The Rust King）前，先拿到 **猛夾陷阱**（Clamping Trap）或 **黏土陷阱** 并升到 5 级；用 **蛻變石**（Orb of Transmutation）与 **增幅石**（Orb of Augmentation）点一下 5 级陷阱武器。 |
| **6–14 级副手** | 武器组 2 配备双持 **巫婆小刀**（Crone Knife） | 6–14 级副手可双持 **巫婆小刀**，15 级以后保持副手带一把 **巫婆小刀** 用来随时放 **暗影斗篷**（Shroud）。 |
| **11 级** | 换用 11 级陷阱底材 | 地上捡或商店买 DPS 最高的一把就行，**千万别浪费通货做这把**！ |
| **16 级** | **核心爆发节点：做 6 词缀 2 孔的 甕陷阱（Urn Trap）** | 前期攒下来的 **巧匠石**（Artificer's Orb）、**點金石**（Orb of Alchemy）、**富豪石**（Regal Orb）、**崇高石**（Exalted Orb）全部留到这里，做一把高伤 2 孔 6 词缀 **甕陷阱**，能舒服用很久。 |
| **33 / 46 级** | 中后期大换代节点 | 符文留给 **16、33、46 级** 这三次大换武器，优先插 **鍛鐵符文**（Iron Rune）。 |

### 2. 各部位词缀优先级与参考底材

| 部位 | 攻略参考底材（繁中 / 英文） | 词缀优先级（从高到低） | Fubgun 实战提醒 |
| :--- | :--- | :--- | :--- |
| **主手（武器组 1）** | **黏土陷阱**（Clay Trap）→ **猛夾陷阱**（Clamping Trap）→ **甕陷阱**（Urn Trap） | 1. **增加物理傷害%**（最高优先）<br>2. **附加物理點傷**（配 %物伤极强）<br>3. **所有陷阱技能寶石等級 +N**<br>4. **附加元素點傷** | 剧情看面板 DPS 对比即可，注意符文与品质加成很大。商店刷到高数值 **%物理傷害** 底子直接买下拉满制作。 |
| **副手（武器组 2）** | **巫婆小刀**（Crone Knife） | 任意底子即可 | 专门用来切武器放 **暗影斗篷**（Shroud）及 52+ 震盪流的 **寒霜爆**。 |
| **鞋子** | **浮雕長靴**（Embossed Boots） | 1. **移動速度**（强制绑定）<br>2. **生命** / **抗性** | 每升 1–2 级必逛商店找移速鞋。**宁可全程穿蓝装移速鞋，也绝不换没移速的黄装鞋！** |
| **手套 / 戒指** | **紗布裹手**（Gauze Wraps）<br>**鍛鐵戒指**（Iron Ring） | 1. **攻擊附加點傷**（冰/火/電/物，谁 DPS 高用谁）<br>2. **攻擊速度**（仅手套有）<br>3. **生命**<br>4. **抗性** | 第一章伤害极度依赖手套和戒指上的攻击点伤；顺手留几颗单抗戒指，打单一元素 Boss 时临时换上能把难度降成白给。 |
| **头盔 / 胸甲 / 腰带** | **護臉之面**（Face Mask）<br>**修士裝束**（Marabout Garb）<br>**寬大腰帶**（Wide Belt） | 1. **高生命**<br>2. **抗性**<br>3. **力量**（腰带专属，补属性需求极好）<br>4. **高閃避 / 能量護盾**（30–40 级后胸甲优先） | 前期不用死磕闪避/护盾底材，高血高抗更稳；30–40 级后再换高数值闪避/护盾胸甲。 |
| **項鍊** | **恆星項鍊**（Stellar Amulet） | 0. **技能等級 +N**（遇到就是毕业）<br>1. **全屬性 / 單屬性**（最适合补力量/敏捷/智慧）<br>2. **生命** / **抗性**<br>3. **精魂**（Spirit，不强求，有的话可多开光环） | 剧情全程可能只掉 2–3 条项链，不依赖它成型，随缘补属性即可。 |
| **藥劑與護符** | **高階生命藥劑**（Greater Life Flask）<br>**高階魔力藥劑**（Greater Mana Flask）<br>**解凍護符**（Thawing Charm） | - 血瓶必找：**% 恢復立即生效**<br>- 蓝瓶找：**提高恢復量** 或 **每秒獲得充能** | 剧情几乎全靠药水回复，到 **10 / 16 / 23 / 30 / 40 / 50 / 60 级** 一定要第一时间找商人换最新档药水！ |

### 3. 符文、抗性与拆解/卖店建议

- **符文（Runes）**：剧情期非常稀缺，别见装备就插。防具只插确定会穿很久的好装备（优先 **抗性 / 生命符文**）；武器只留给 **16、33、46 级** 三次大升级（插 **鍛鐵符文**）。
- **抗性（Resistances）**：剧情本身并不是按 75% 满抗平衡的，**不用为了凑 75% 满抗硬穿垃圾装**，随缘堆即可；打特定元素 Boss 吃力时再换上背包里备用的单抗戒指。
- **拆解 vs 卖店（极重要）**：
  - **带品质的武器** → 全部拿去**拆解台**拆 **磨刀石**（Blacksmith's Whetstone）。
  - **带插槽的装备** → 可拆 **巧匠石**（Artificer's Orb），优先级略低于品质武器。
  - **普通稀有（黄）装** → **直接卖给商人换金币，不要拆！** 金币攒着到 **第三章、第四章** 用来赌博换好底子装。

---

## 三、分阶段技能连法与实战手法（6 个完整阶段）

---

### 阶段 1：1–5 级（海滩起步 → 第一章前期）

- **辅助宝石属性需求**：力量 5 ｜ 敏捷 0 ｜ 智慧 5
- **前期拿技能宝石顺序**：
  1. 海滩起步拿 **暗影斗篷**（Shroud）
  2. 进城镇拿 **毒蛇打擊**（Viper Strike）
  3. **皆伐**（Clearfell）拿 **虛空匕首**（Ethereal Knives）
  4. **泥濘地穴**（Mud Burrow）击杀 **吞噬者**（Devourer）掉的 2 级宝石选 **冰凍陷阱**（Freezing Trap）
  5. **赤谷**（Red Vale）击杀 **鏽王**（The Rust King）掉的 3 级宝石选 **震盪陷阱**（Concussive Trap）
  6. 若路上多掉技能宝石，立刻刻一颗 **寒霜爆**（Frost Bomb）
- **前期 Boss 击杀推荐路线**（最顺滑节奏）：
  > **吞噬者（泥濘地穴 / Mud Burrow）** → **腐敗獸群．貝伊拉（皆伐 / Clearfell）** → **女巫阿瑞阿涅（格雷爾林地小屋 / Grelwood）** → **鏽王（赤谷 / Red Vale）**
  > *(熟练老手可直接跳过吞噬者，但打它会多给 1 颗技能宝石和 1 颗辅助宝石，开荒强烈建议打。)*
- **前期辅助宝石刻录顺序**：**野性殘暴 I** → **霜咬 I** → **集中範圍** → **元素武裝 I**

| 主技能（繁中 / 英文） | 辅助宝石连接（括号为全局顺序） | 用途说明 |
| :--- | :--- | :--- |
| **彈片陷阱**（Shrapnel Trap） | 暂无 | 免费自带，给目标叠 **穿刺**（Impale） |
| **毒蛇打擊**（Viper Strike） | **野性殘暴 I**（Brutality I）`①` | 6 级前当填补技：没 **冰凍陷阱** 且目标已有 **穿刺** 时补刀 |
| **冰凍陷阱**（Freezing Trap） | **霜咬 I**（Ice Bite I）`②` | 主力清怪与冻结技 |
| **虛空匕首**（Ethereal Knives） | 暂无 | 仅在潜行状态下使用 |
| **寒霜爆**（Frost Bomb） | 暂无 | 多余技能宝石提前刻好，为打 Boss 挂冰冷 **曝曬** 做准备 |
| **暗影斗篷**（Shroud） | 暂无 | 核心位移 + 进潜行 + 返还 1 层陷阱冷却（击杀重置） |

**1–5 级实战循环**：
- **常规清图 / Boss**：**暗影斗篷**（进潜行）→ **虛空匕首**（仅潜行时丢）→ **冰凍陷阱**。
- 6 级前如果 **冰凍陷阱** 进冷却：目标身上没 **穿刺** 就丢 **彈片陷阱**，已有 **穿刺** 就用 **毒蛇打擊** 补伤害。

---

### 阶段 2：6–14 级（解锁震盪陷阱，进入碎冰爆发期）

- **辅助宝石属性需求**：力量 15 ｜ 敏捷 5 ｜ 智慧 10 ｜ **精魂预算**：30

| 主技能（繁中 / 英文） | 辅助宝石连接（括号为全局顺序） | 核心作用 |
| :--- | :--- | :--- |
| **震盪陷阱**（Concussive Trap） | **集中範圍**（Concentrated Area）`①` + **元素武裝 I**（Elemental Armament I）`②` | 6 级解锁的核心「冻结引爆结算技」，碎冰伤害极高 |
| **冰凍陷阱**（Freezing Trap） | **霜咬 I**（Ice Bite I）`③` + **元素武裝 I**（Elemental Armament I）`④` | 清图 + 触发冻结 + 引出 **穿刺** |
| **彈片陷阱**（Shrapnel Trap） | **野性殘暴 I**（Brutality I）`⑤` + **重新佈署 I**（Rearm I）`⑥` | 每个陷阱挂 3 层 **穿刺**，铺满 4 个 = 12 层穿刺 |
| **寒霜爆**（Frost Bomb） | 暂无 | 打 Boss 挂冰冷 **曝曬** |
| **閃電風暴**（Thunderstorm） | 暂无 | 挂 **浸透**（Drench）减益提高冰冻累积，22 级换 **冰凍印記** 前非常好用 |
| **暗影斗篷**（Shroud） | 暂无 | 位移 + 刷新陷阱冷却 |
| **虛空匕首**（Ethereal Knives） | 暂无 | 伤害够时可直接省掉不按 |
| **冰霜之捷**（Herald of Ice）`精魂 30` | 暂无 | 精魂光环，碎冰炸图极爽 |

**6–14 级实战循环**：
- **清小怪**：伤害够直接 **冰凍陷阱** → **震盪陷阱**；伤害略差就补起手 **暗影斗篷** → **虛空匕首** → **冰凍陷阱** → **震盪陷阱**。
- **Boss 标准爆发连招**：
  > 预铺 **4× 彈片陷阱**（叠加 12 层穿刺）→ 预放 **閃電風暴**（挂浸透）→ 预放 **寒霜爆**（挂曝晒）→ 丢 **2× 冰凍陷阱** → Boss 冻住后连丢 **3× 震盪陷阱** → **暗影斗篷** 返还冷却循环。
  > *(12 层穿刺下只要武器不差，2 个 **冰凍陷阱** 就能冻住 Boss；若冻不住可在第 2 个前多补 **2× 彈片陷阱**。)*

---

### 阶段 3：15–30 级（16 级换甕陷阱 + 补元素要害 / 冰凍印記 / 火焰陷阱）

- **辅助宝石属性需求**：力量 35 ｜ 敏捷 10 ｜ 智慧 35 ｜ **精魂预算**：30

| 主技能（繁中 / 英文） | 辅助宝石连接（括号为全局顺序） | 本阶段改动要点 |
| :--- | :--- | :--- |
| **冰凍陷阱**（Freezing Trap） | **霜咬 I**（Ice Bite I）`①` + **元素武裝 I**（Elemental Armament I）`②` + **範圍擴大 II**（Magnified Area II）`③` | 补大范围，清图更顺 |
| **震盪陷阱**（Concussive Trap） | **集中範圍**（Concentrated Area）`④` + **元素武裝 II**（Elemental Armament II）`⑪` + **元素專注**（Elemental Focus）`⑭` | 12/12 新版改连 **元素專注** 拉高元素碎冰爆发；**只在目标被冰冻后使用** |
| **寒霜爆**（Frost Bomb） | **強力曝曬**（Potent Exposure）`⑤` | **切记保持宝石等级同步提升**，否则挂不上曝晒！对 **震盪陷阱** 增伤极大 |
| **冰凍印記**（Freezing Mark） | **延長持續時間 I**（Prolonged Duration I）`⑥` | 22 级替换 **閃電風暴**：加速冻结且冻结后给 **30% 额外冰冷伤害**；Boss 与金怪必挂 |
| **冰霜之捷**（Herald of Ice）`精魂 30` | **範圍擴大 I**（Magnified Area I）`⑦` + **元素武裝 I**（Elemental Armament I）`⑧` | 连锁炸群怪 |
| **彈片陷阱**（Shrapnel Trap） | **野性殘暴 I**（Brutality I）`⑨` + **重新佈署 I**（Rearm I）`⑩` | 预铺叠穿刺 |
| **暗影斗篷**（Shroud） | **疾速攻擊 II**（Rapid Attacks II）`⑫` | 加快出招手感，核心位移与返还冷却 |
| **元素要害**（Elemental Weakness） | **延長持續時間 I**（Prolonged Duration I）`⑬` | 12/12 新增诅咒，进一步压低 Boss 冰抗放大碎冰伤害 |
| **火焰陷阱**（Fire Trap） | **燐火**（Wildfire）`⑮` + **元素武裝 II**（Elemental Armament II）`⑯` | 12/12 新增补充输出/点燃扩散陷阱 |

**15–30 级实战变化**：
- **拿到第一次昇華（專業規劃）后，可以安心把 虛空匕首（Ethereal Knives） 彻底扔掉了**。
- **Boss 标准爆发连招**：
  > 预铺 **4× 彈片陷阱** → 预放 **寒霜爆** → 挂 **冰凍印記** → 挂 **元素要害** → 丢 **2× 冰凍陷阱** → 冻住后连丢 **3× 震盪陷阱** → **暗影斗篷** 返还冷却循环。

---

### 阶段 4：31–51 级（二升飛鏢陷阱联动 + 闇影引爆核爆）

- **辅助宝石属性需求**：力量 40 ｜ 敏捷 20 ｜ 智慧 60 ｜ **精魂预算**：60

| 主技能（繁中 / 英文） | 辅助宝石连接（括号为全局顺序） | 本阶段新增与升级要点 |
| :--- | :--- | :--- |
| **彈片陷阱**（Shrapnel Trap） | **野性殘暴 II**（Brutality II）`①` + **重新佈署 I**（Rearm I）`②` + **集中範圍**（Concentrated Area）`③` | 升级为 2 阶辅助 |
| **冰凍陷阱**（Freezing Trap） | **霜咬 II**（Ice Bite II）`④` + **元素武裝 II**（Elemental Armament II）`⑤` + **深度冰凍**（Deep Freeze）`⑥` | **深度冰凍** 显著延长冻结时间，让 **暗影斗篷** + **引爆** 连招窗口极宽松 |
| **震盪陷阱**（Concussive Trap） | **集中範圍**（Concentrated Area）`⑦` + **元素武裝 II**（Elemental Armament II）`⑧` + **元素專注**（Elemental Focus）`㉑` | 配合潜行 **引爆** 打 60% 更多伤害核爆 |
| **寒霜爆**（Frost Bomb） | **強力曝曬**（Potent Exposure）`⑨` | 保持宝石等级 |
| **冰凍印記**（Freezing Mark） | **延長持續時間 I**（Prolonged Duration I）`⑩` + **永恆印記**（Eternal Mark）`⑪` | 首次触发不消耗印记 |
| **暗影斗篷**（Shroud） | **隱匿**（Conceal）`⑫` | 进入匿踪时自动叠加 **闇影**（Darkness）层数 |
| **冰霜之捷**（Herald of Ice）`精魂 30` | **範圍擴大 I**（Magnified Area I）`⑬` + **元素武裝 I**（Elemental Armament I）`⑭` | 清图连锁 |
| **拾荒者護板**（Scrap Collector）`精魂 30` | **和諧殘跡 II**（Harmonic Remnants II）`⑮` | 陷阱引爆掉残片，自动补充能并扩大拾取范围 |
| **元素要害**（Elemental Weakness） | **強效詛咒**（Heightened Curse）`⑯` + **效率 I**（Efficiency I）`⑰` | 强化降抗幅度并降低蓝耗 |
| **飛鏢陷阱**（Dart Traps）*（二升赠送）* | **活躍閃電 II**（Living Lightning II）`⑱` + **連鎖 II**（Chain II）`⑲` + **分裂**（Fork）`⑳` | 二升 **目標：帝王試煉迷宮** 自动触发，召唤连锁闪电自动引出满身 **穿刺**！ |
| **火焰陷阱**（Fire Trap） | **燐火**（Wildfire）`㉒` + **點燃 II**（Ignite II）`㉓` + **元素武裝 II**（Elemental Armament II）`㉔` | 补充清怪/持续伤害 |

**31–51 级 Boss 终极核爆连招**：
> 预铺 **4× 彈片陷阱** → 预放 **寒霜爆** → 挂 **冰凍印記** → 挂 **元素要害** → 丢 **2× 冰凍陷阱** → Boss 冻住后：**暗影斗篷**（进潜行叠闇影）→ 连丢 **4× 震盪陷阱** → 按 **引爆**（Detonate）！
> *(按 Fubgun 计算：只要手上有 30 层 **闇影**，用 **引爆** 一键触发 4 个 **震盪陷阱** 会直接获得 **60% 更多伤害**！)*

---

### 阶段 5A：52+ 级 · 群集陷阱流（Cluster，物理穿刺感电转型）

- **辅助宝石属性需求**：力量 30 ｜ 敏捷 60 ｜ 智慧 40 ｜ **精魂预算**：60
- **三升方向**：**目標：馬雷葛蘿的工作坊**（Target: Maligaro's Workshop）
- **定位**：52 级解锁 **群集陷阱** 后转为高上限物理穿刺 + 感电 + 混沌毒爆体系，彻底替代 **震盪陷阱**。

| 主技能（繁中 / 英文） | 辅助宝石连接（括号为全局顺序） | 本阶段职责 |
| :--- | :--- | :--- |
| **群集陷阱**（Cluster Trap） | **範圍擴大 II**（Magnified Area II）`①` + **野性殘暴 II**（Brutality II）`②` + **審慎**（Deliberation）`③` + **重新佈署 II**（Rearm II）`④` | **主力单体（Boss & 金怪）**：单发砸出 15+ 层高倍率穿刺 |
| **冰凍陷阱**（Freezing Trap） | **重新佈署 II**（Rearm II）`⑤` + **霜咬 II**（Ice Bite II）`⑲` + **元素武裝 II**（Elemental Armament II）`⑳` | 触发 **霜咬 II** 增益 + 引出穿刺 |
| **虛無陷阱**（Null Trap） | **混沌同調**（Chaos Attunement）`⑥` + **重新佈署 II**（Rearm II）`⑦` + **範圍擴大 II**（Magnified Area II）`⑧` | **一键清普通怪群**（不用于打 Boss） |
| **感電陷阱**（Electrocution Trap） | **神經超載**（Neural Overload）`⑨` + **亢奮**（Innervate）`⑩` + **重新佈署 II**（Rearm II）`⑪` | 使所有穿刺带电大幅增伤；**丢完 1 个 群集陷阱 后必紧接它** |
| **暗影斗篷**（Shroud） | **隱匿**（Conceal）`⑫` + **疾速攻擊 III**（Rapid Attacks III）`㉒` + **盛怒 III**（Rage III）`㉓` | 位移 + 返还冷却 + 叠闇影与盛怒 |
| **拾荒者護板**（Scrap Collector）`精魂 30` | **和諧殘跡 II**（Harmonic Remnants II）`⑬` | 续航补充能 |
| **絕望**（Despair） | **強效詛咒**（Heightened Curse）`⑭` + **效率 II**（Efficiency II）`⑮` | **三升后**核心增伤诅咒；**三升之前先用 脆弱（Vulnerability）** |
| **彈片陷阱**（Shrapnel Trap） | **野性殘暴 II**（Brutality II）`⑯` + **集中範圍**（Concentrated Area）`⑰` + **重新佈署 II**（Rearm II）`⑱` | 开战预铺穿刺 |
| **風魔舞者**（Wind Dancer）`精魂 30` | **擊退**（Knockback）`㉑` | 后期防御向精魂光环 |
| **飛鏢陷阱**（Dart Traps）*（二升赠送）* | **活躍閃電 II**（Living Lightning II）`㉔` + **分裂**（Fork）`㉕` + **連鎖 II**（Chain II）`㉖` | 丢陷阱时自动触发，生成连锁闪电全自动引出满身带电穿刺！ |

**52+ 群集流实战循环**：
- **普通怪群**：单丢 **虛無陷阱** 一键清屏；遇到金怪用 **1× 群集陷阱** → **1× 感電陷阱** 秒杀。
- **Boss 标准爆发连招**：
  > 预铺 **4× 彈片陷阱** → **群集陷阱** → 挂 **絕望**（三升前用 **脆弱**）→ **感電陷阱** → **群集陷阱** → **感電陷阱** *(视情况穿插 1 个 **冰凍陷阱**)*。

---

### 阶段 5B：52+ 级 · 震盪陷阱流（Concussive，碎冰引爆备选路线）

- **辅助宝石属性需求**：力量 35 ｜ 敏捷 20 ｜ 智慧 50 ｜ **精魂预算**：60
- **三升方向**：**宏偉劫盜**（The Grand Heist）→ 选择 **卡迪根的巨作**（Cadigan's Masterwork）
- **定位**：12/12 新增的备选 52+ 路线！如果你更习惯 31–51 级的**冰冻 + 震盪碎冰 + 闇影引爆**手感，可以直接一路玩到进异界，并把 24/24 双武器组天赋全拉满。

| 主技能（繁中 / 英文） | 绑定武器组 | 辅助宝石连接（括号为全局顺序） |
| :--- | :--- | :--- |
| **彈片陷阱**（Shrapnel Trap） | 武器组 1 | **野性殘暴 II**（Brutality II）`①` + **重新佈署 I**（Rearm I）`②` + **集中範圍**（Concentrated Area）`③` |
| **冰凍陷阱**（Freezing Trap） | 武器组 1 | **霜咬 II**（Ice Bite II）`④` + **元素武裝 II**（Elemental Armament II）`⑤` + **深度冰凍**（Deep Freeze）`⑥` |
| **震盪陷阱**（Concussive Trap） | 武器组 1 | **集中範圍**（Concentrated Area）`⑦` + **元素武裝 II**（Elemental Armament II）`⑧` + **元素專注**（Elemental Focus）`㉑` |
| **寒霜爆**（Frost Bomb） | **武器组 2** | **強力曝曬**（Potent Exposure）`⑨` |
| **冰凍印記**（Freezing Mark） | 武器组 1 | **延長持續時間 I**（Prolonged Duration I）`⑩` + **永恆印記**（Eternal Mark）`⑪` |
| **暗影斗篷**（Shroud） | **武器组 2** | **隱匿**（Conceal）`⑫` |
| **冰霜之捷**（Herald of Ice）`精魂 30` | 常驻 | **範圍擴大 I**（Magnified Area I）`⑬` + **元素武裝 I**（Elemental Armament I）`⑭` |
| **拾荒者護板**（Scrap Collector）`精魂 30` | 常驻 | **和諧殘跡 II**（Harmonic Remnants II）`⑮` |
| **元素要害**（Elemental Weakness） | 武器组 1 | **效率 I**（Efficiency I）`⑯` + **延長持續時間 I**（Prolonged Duration I）`⑰` |
| **飛鏢陷阱**（Dart Traps）*（二升赠送）* | 自动触发 | **活躍閃電 II**（Living Lightning II）`⑱` + **連鎖 II**（Chain II）`⑲` + **分裂**（Fork）`⑳` |
| **引爆**（Detonate） | 武器组 1 | 暂无 |

**52+ 震盪流 Boss 爆发连招**：
> 预铺 **4× 彈片陷阱** → 预放 **寒霜爆**（切武器组 2 吃高曝晒天赋）→ 挂 **冰凍印記** → 挂 **元素要害** → 丢 **2× 冰凍陷阱** → Boss 冻住后：**暗影斗篷**（进潜行叠 30 闇影）→ 连丢 **4× 震盪陷阱** → 按 **引爆**（Detonate）一键核爆！

---

## 四、潛伏者昇華顺序与全阶段天赋树

### 1. 潛伏者（Infiltrator）昇華点法顺序

前两升两条路线完全一致，**第三升按你的 52+ 路线二选一**：

1. **專業規劃**（Expert Planning）：`非立即生效的冷卻技能冷卻使用次數 +1`；`冷卻回復速度提高 30%`（**一升必点**，手感质变，点完即可扔掉 **虛空匕首**）
2. **目標：帝王試煉迷宮**（Target: The Lord's Labyrinth）：`當你的危害（陷阱）引爆時觸發飛鏢陷阱`；`賦予技能：飛鏢陷阱`（**二升必点**，连上 **活躍閃電 II** 全自动引出穿刺）
3. **目標：馬雷葛蘿的工作坊**（Target: Maligaro's Workshop）：`你施加的穿刺轉化為靈體穿刺`；`引出穿刺造成的混沌範圍傷害會施加神經毒素`（**52+ 群集陷阱流三升**，点完把 **脆弱** 换成 **絕望**）
4. **宏偉劫盜**（The Grand Heist）：`賦予二選一技能（可隨時切換）：伊澤洛的原型 / 卡迪根的巨作`（**52+ 震盪陷阱流三升**，攻略选择 **卡迪根的巨作** / Cadigan's Masterwork）

### 2. 属性点分配原则

- **过路小属性点**：**缺什么属性就点什么属性**（优先满足主技能与辅助宝石的力/敏/智需求）。
- **不缺属性时默认点 敏捷（Dexterity）**。
- 中后期多留意 **全屬性項鍊**（如 **恆星項鍊**）和带 **力量** 的腰带，能省下大量天赋属性点。

### 3. 全阶段天赋树走线图与核心显著天赋

> [!NOTE]
> 以下 5 张均为 12 月 12 日最新完整版天赋树截图（中心盘同时高亮了当前阶段的昇華点），**点击任意图片均可全屏放大查看连线细节**。双武器组天赋（Set 1 / Set 2）从 **15–30 级**开始启用。

#### 3.1 前期起步（Lv 1–14，7 → 16 点）

- **1–5 级优先**：**靈巧雙手**（Nimble Hands）→ **弱點**（Weak Points）
- **6–14 级补点**：**連續攻擊**（Concussive Attack）→ **審慎計畫**（Careful Planning）

![Lv 1–5 起步天赋与一升中心盘](images/tree_01_lvl_1_5.png)

#### 3.2 中期发力（Lv 15–30，主干 38 点 + 武器组 1：6 点 / 武器组 2：4 点）

- **主干核心顺序**：**靈巧雙手** → **弱點** → **審慎計畫** → **殺手本能**（Killer Instinct）→ **工程謎團**（Engineering Enigma，陷阱充能 +1）→ **專業工兵**（Specialty Sapper，冻结/触电可额外消耗 1 次）→ **催化觸發**（Catalytic Trigger）
- **武器组 1（陷阱输出）**：**恐懼癱瘓**（Paralysed in Fear）、**連續攻擊**（Concussive Attack）
- **武器组 2（匕首潜行）**：**來自暗影**（From the Shadows）、**影行**（Shadewalk）

![Lv 15–30 完整天赋树与双武器组分支](images/tree_02_lvl_15_30.png)

#### 3.3 中后期成型（Lv 31–51，主干 61 点 + 武器组 1/2 + 4 点昇華）

- **新增主干核心**：**眩旋橫掃**（Dizzying Sweep）、**破壞裝置**（Devastating Devices，破潜行触发陷阱超高重新武装几率）、**巧妙構築**（Clever Construction，陷阱技能等级 +1 & 陷阱上限 +1）、**狂亂延伸**（Frantic Reach）、**凋落尖刺**（Blighted Barbs）
- **武器组 1**：**連續攻擊**、**恐懼癱瘓** ｜ **武器组 2**：**來自暗影**、**影行**

![Lv 31–51 完整天赋树与二升中心盘](images/tree_03_lvl_31_51.png)

#### 3.4 后期分支 A：Lv 52+ 群集陷阱流（主干 76 点 + 双武器组 + 4 点昇華）

在 31–51 级基础上，向右侧深度补齐**穿刺上限与穿刺倍率大点**：
- **新增核心**：**組織切除**（Necrosectomy）、**拷問者的快感**（Torturer's Thrill）、**活體解剖**（Vivisection，目标最大穿刺 +5）、**無盡苦痛**（Lasting Anguish，额外引出穿刺）
- **武器组 1**：**恐懼癱瘓**、**連續攻擊** ｜ **武器组 2**：**來自暗影**、**影行**

![Lv 52+ 群集陷阱流完整天赋树](images/tree_04_lvl_52_cluster.png)

#### 3.5 后期分支 B：Lv 52+ 震盪陷阱流（主干 89 点 + 武器组 1/2 全满 24 点 + 6 点昇華）

舍弃穿刺右侧集群，全力往上方拉满**冰冻增伤、无视冰抗与强效曝晒集群**：
- **新增核心**：**十重打擊**（Tenfold Attacks）、**如履薄冰**（Thin Ice，对冰冻敌人击中伤害 +50%）、**厚重冰霜**（Heavy Frost，击中无视冰冻敌人非负元素抗性）、**剝離防禦**（Stripped Defences，曝晒额外降抗 5%）、**過度曝曬**（Overexposure，曝晒效果 +40%）、**致盲打擊**（Blinding Strike）

![Lv 52+ 震盪陷阱流完整天赋树与三升中心盘](images/tree_05_lvl_52_concussive.png)

---

## 五、全章节剧情永久奖励速查表（照单打勾不漏点）

### 1. 必选分支奖励（Choices）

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

### 2. 额外武器组天赋点（+2 点 / 处）

| 章节 | 地图与目标（繁中 / 英文） | 奖励 |
| :--- | :--- | :--- |
| **第一章** | **獵場**（Hunting Grounds）— 擊殺 **鴉鈴**（The Crowbell） | +2 武器套裝天賦點 |
| **第一章** | **奧格姆農地**（Ogham Farmlands）— 拾取魯特琴交給 **烏娜**（Una's Hut） | +2 武器套裝天賦點 |
| **第二章** | **凱斯城**（Keth）— 擊殺 **卡巴拉**（Kabala, Constrictor Queen） | +2 武器套裝天賦點 |
| **第二章** | **戴斯哈**（Deshar）— 拾取 **遺書**（Final Letter）回城交付 | +2 武器套裝天賦點 |
| **第三章** | **叢林遺跡**（Jungle Ruins）— 擊殺 **神威銀拳**（Mighty Silverfist） | +2 武器套裝天賦點 |
| **第三章** | **阿戈拉**（Aggorat）— 獻祭 **犧牲之心**（Blood Sacrifice） | +2 武器套裝天賦點 |
| **第四章** | **旅途終點**（Journey's End）— 擊殺 **哈特林船長**（Captain Hartlin） | +2 武器套裝天賦點 + 13 級技能寶石 |
| **第四章** | **亡者之殿**（Halls of the Dead）— 擊殺 **白之亞瑪**（Yama The White） | +2 武器套裝天賦點 |
| **間章** | **狼堡**（Wolvenhold）— 擊殺 **歐斯溫**（Oswin, the Dread Warden） | +2 武器套裝天賦點 |
| **間章** | **卡里交匯道**（The Khari Crossing）— 擊殺 **艾克提與艾能德**（Akthi and Anundr） | +2 武器套裝天賦點 |
| **間章** | **狂嗥洞穴**（Howling Caves）— 擊殺 **怪異雪獸**（The Abominable Yeti） | +2 武器套裝天賦點 |

### 3. 永久抗性、精魂、血量与功能解锁

| 章节 | 地图与目标（繁中 / 英文） | 永久奖励 |
| :--- | :--- | :--- |
| **第一章** | **皆伐**（Clearfell）— **貝伊拉**（Beira of the Rotten Pack） | **+10% 冰冷抗性** |
| **第一章** | **弗雷索恩**（Freythorn）— **迷霧之王**（The King in the Mists） | **+30 精魂**（Spirit） |
| **第一章** | **奧格姆宅第**（Ogham Manor）— **活體儀式．坎德爾馬斯**（Candlemass） | **+20 最大生命** |
| **第二章** | **戴斯哈尖塔**（The Spires of Deshar）— **卡洛翰的姊妹**（Sisters of Garukhan） | **+10% 閃電抗性** |
| **第三章** | **吉卡尼的機械迷城**（Jiquani's Machinarium）— **黑顎**（Blackjaw, the Remnant） | **+10% 火焰抗性** |
| **第三章** | **阿札克泥沼**（The Azak Bog）— **沼澤女巫．伊格納杜克**（Ignagduk） | **+30 精魂**（Spirit） |
| **第三章** | **熔火寶庫**（The Molten Vault）— 通關解鎖 | 解鎖 **重鑄台**（Reforging Bench） |
| **第四章** | **悉妮蔻拉之眼**（Eye of Hinekora）— 納瓦莉安息處（Navali's Rest） | **最大魔力提高 5%** |
| **間章** | **卡里交匯道**（The Khari Crossing）— 熔火神殿（Molten Shrine） | **最大生命提高 5%** |
| **間章** | **克里亞村**（Kriar Village）— **萊塔拉**（Lythara, the Wayward Spear） | **+40 精魂**（Spirit） |

---

## 六、附录：游戏内繁中 / 英文术语速查表

方便在繁中客户端刻宝石、搜集市、或对照外网视频时直接 `Ctrl+F` 检索：

| 类别 | 游戏内繁中名称 | 英文原名 |
| :--- | :--- | :--- |
| 职业 / 昇華 | **暗影刺客** / **潛伏者** | Shadow / Infiltrator |
| 潛伏者昇華 | **專業規劃** / **目標：帝王試煉迷宮** / **目標：馬雷葛蘿的工作坊** / **宏偉劫盜** | Expert Planning / Target: The Lord's Labyrinth / Target: Maligaro's Workshop / The Grand Heist |
| 主动技能 | **暗影斗篷** / **引爆** / **冰凍陷阱** / **震盪陷阱** | Shroud / Detonate / Freezing Trap / Concussive Trap |
| 主动技能 | **彈片陷阱** / **感電陷阱** / **群集陷阱** / **虛無陷阱** | Shrapnel Trap / Electrocution Trap / Cluster Trap / Null Trap |
| 主动技能 | **火焰陷阱** / **飛鏢陷阱** / **毒蛇打擊** / **虛空匕首** | Fire Trap / Dart Traps / Viper Strike / Ethereal Knives |
| 诅咒 / 印记 / 辅助法术 | **寒霜爆** / **閃電風暴** / **冰凍印記** / **元素要害** / **絕望** / **脆弱** | Frost Bomb / Thunderstorm / Freezing Mark / Elemental Weakness / Despair / Vulnerability |
| 精魂增益 | **冰霜之捷** / **拾荒者護板** / **風魔舞者** | Herald of Ice / Scrap Collector / Wind Dancer |
| 辅助宝石 | **野性殘暴** / **霜咬** / **集中範圍** / **元素武裝** / **元素專注** | Brutality / Ice Bite / Concentrated Area / Elemental Armament / Elemental Focus |
| 辅助宝石 | **重新佈署** / **範圍擴大** / **審慎** / **強力曝曬** / **延長持續時間** | Rearm / Magnified Area / Deliberation / Potent Exposure / Prolonged Duration |
| 辅助宝石 | **深度冰凍** / **永恆印記** / **神經超載** / **亢奮** / **隱匿** | Deep Freeze / Eternal Mark / Neural Overload / Innervate / Conceal |
| 辅助宝石 | **疾速攻擊** / **燐火** / **點燃 II** / **盛怒 III** / **連鎖 II** / **分裂** | Rapid Attacks / Wildfire / Ignite II / Rage III / Chain II / Fork |
| 辅助宝石 | **和諧殘跡** / **混沌同調** / **強效詛咒** / **效率** / **擊退** / **活躍閃電** | Harmonic Remnants / Chaos Attunement / Heightened Curse / Efficiency / Knockback / Living Lightning |
| 核心武器底材 | **黏土陷阱** / **猛夾陷阱** / **甕陷阱** / **巫婆小刀** | Clay Trap / Clamping Trap / Urn Trap / Crone Knife |
| 通货 / 符文 | **巧匠石** / **磨刀石** / **鍛鐵符文** / **解凍護符** | Artificer's Orb / Blacksmith's Whetstone / Iron Rune / Thawing Charm |
