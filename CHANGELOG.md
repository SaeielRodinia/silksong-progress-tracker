# 更新日志

## v0.1.0-beta.6（测试版 / Pre-release）

修复可装备工具因存档内部名与展示名不一致而误判「未获得」的问题。

### 可装备：存档内部名映射修复

- 游戏存档 `playerData.Tools.savedData[].Name` 保存的是内部名（如三重镖为 `Tri Pin`），跟踪器此前用展示名（`Threefold Pin`）匹配，导致已获得工具恒显示「未获得」。本版新增 `EQUIP_TOOL_ALIAS` 18 组展示名 → 内部名映射与 `equipToolState()`，统一判定已获得状态与剩余数量。
- 涉及工具：三重镖（`Tri Pin`）、弧爪 / 曲镰（`Curve Claws` / `Curve Claws Upgraded`）、爆燃囊（`Pimpilo`）、燧石板（`Flintstone`）、陷阱设置器（`Silk Snare`）、丝弹三变体（`WebShot Weaver` / `Forge` / `Architect`）、双生爪镜（`Dazzle Bind Upgraded`）、记忆晶石（`Revenge Crystal`）、纯净花环（`Maggot Charm`）、伏特丝（`Zap Imbuement`）、针徽（`Pinstress Tool`）、蛛丝弦（`Musician Charm`）、丝速脚环（`Sprintmaster`）、盐爆弹（`Dustpilo`）、寻宝仪（`Treasure Tracker`）。
- 全物品存档实测：可装备已获得 51/79 → 64/79，工具综合 87.2%（239/274）→ 92.0%（252/274）。
- 其余内容与 v0.1.0-beta.5 相同。

## v0.1.0-beta.5（测试版 / Pre-release）

补齐全部收集物图标。

### 收集物图标补齐

- 此前 24 项收集物有图标、20 个祈愿交付物使用子类型占位图标；本版从灰机 wiki 补充 19 张祈愿交付物图标（圣咏披风的两个存档名 `Dresses` / `Song Pilgrim Cloak` 共用 `choir_cloak.png`），`collect_icons/` 共 43 张，44 项收集物 / 祈愿交付物全部显示游戏内图标。
- 新增图标：苔莓 `mossberry.png`、圣咏披风 `choir_cloak.png`、花芯 `pollip_heart.png`、朝圣者披肩 `pilgrim_shawl.png`、破毛皮 `ragpelt.png`、精制刺针 `fine_pin.png`、银光铃铛 `silver_bell.png`、送货员的熏肉 `couriers_rasher.png`、烤焦/切碎/穿透的内脏 `seared_organ.png` / `shredded_organ.png` / `skewered_organ.png`、硬壳果 `crustnut.png`、腌淤秽蛆 `pickled_muckmaggot.png`、陈年蜜露 `vintage_nectar.png`、燧晶 `flintgem.png`、蟑螂内脏 `roach_guts.png`、棘刺芯 `spine_core.png`、生质液 `plasmium.png`、王冠碎片 `crown_fragment.png`。
- 其余内容与 v0.1.0-beta.4 相同。

## v0.1.0-beta.4（测试版 / Pre-release）

强化来源全部逐项判定、收集物改为两类判定并单独跟踪「已交出/消耗」状态。

### 收集物：两类判定 + 「已交出/消耗」独立状态

- 统计范围改为**非 DLC 共 44 项 = 24 项收集物 + 20 个祈愿交付物**；新增第 8 个子类型组「祈愿交付物」，并排除 DLC 场景点位（悲伤之海 `Bay_*` 等）与 DLC 遗物（如 `Ancient Egg`）的判定、统计与地图图钉。
- 区分两类收集物，避免交出或消耗后误判为未收集：
  - **一次性收集物（14 项）**：羽毛笔、骨底音筒 / 织者音筒 / 圣咏音筒 / 封印票据 / 织者图腾 5 类遗物、各类钥匙、机枢之心碎片、素材。获得后永久计入「已收集」，依据永久存档字段（`hasQuill` / `PurchasedArchitectKey` / `MerchantEnclaveWardKey` / `BelltownHouseUnlocked` / `HasSlabKeyA-C` / `ConstructedMaterium` 等）、遗物面板记录（`Relics.savedData.IsCollected/IsDeposited`）或唯一地图拾取点判定。
  - **可消耗 · 可交付收集物（30 项）**：20 个祈愿交付物及念珠串、碎片袋、制造金属等。交出或消耗后持有数量归 0，但「已收集」永久保留，并单独标出「已交出/消耗」（依据交付标志 `GourmandGiven*` 与苔莓三地德鲁伊标记、关联祈愿已完成或累计记录等）。
- 卡片同时显示「已收集」「持有 N」「已交出/消耗」等独立标签；来源页新增「判定依据」框，逐项列明当前持有、永久标记、遗物记录、关联祈愿、交付标志字段名、地图拾取标记与结论；收集物页顶部新增「判定口径」说明。
- 顶部统计条收集物部分改为「总收集物 / 已收集 / 已交出·消耗 / 未收集」四项计数；收集物进度按 44 项非 DLC 收集物的「已收集」计算。

### 强化：全部 46 条来源均可逐项判定

- 商店购买与穆什卡赠予接入存档字段（`PurchasedBonebottomHeartPiece`、`MerchantEnclaveShellFragment`、`PurchasedBelltownSpoolSegment`、`MetCaravanTroupeLeaderJudge`、`MerchantEnclaveSpoolPiece`、`purchasedGrindleSpoolPiece`），祈愿奖励接入任务完成状态（`Beastfly Hunt`、`Sprintmaster Race`、`Destroy Thread Cores`、`Ant Trapper`、`Save Sherma`）。
- 拾取点判定兼容 `Heart Piece (1)` / `Silk Spool (N)` 等编号变体；所有来源均显示「已获得 / 未获得」，不再出现「未确认」。

### 其他

- 界面统计条、任务收集进度与英文文案同步上述口径。
- 已知限制：见 README「支持范围与已知限制」；其余与 v0.1.0-beta.3 相同。

## v0.1.0-beta.3（测试版 / Pre-release）

新增 **强化** 板块与顶部进度统计条；强化板块沿用可装备板块的折叠分组 + 点击展开交互，并支持中英文双语。

### 新增：强化板块

- 新增「强化」导航与页面，覆盖四类强化共 **46 条来源**：
  - **织针升级** 5 级（显示各等级伤害）；
  - **面具碎片** 20 块；
  - **丝线轴** 18 块；
  - **丝心** 3 颗。
- 分组折叠、点击条目展开详情；每条来源显示「已获得 / 未获得 / 未确认」，并附「📍 定位 →」跳转地图并高亮对应位置（同坐标来源合并为一个图钉，提示条列出全部来源，返回按钮回到强化页）。
- 逐点状态精确判定：
  - 面具碎片与丝线轴读取存档 `persistentBools` 中 `Heart Piece` / `Silk Spool` 的逐场景拾取标记（有标记 = 已获得，无标记 = 未获得）；
  - 丝心按对应 Boss 击败状态判定（钟道兽 / 失缚怨魂 / 蕾丝）；
  - 商店购买与穆什卡赠予暂无逐项存档标记，显示为「未确认」。
- 非剧透 / 剧透双模式：非剧透只显示已获得的强化，以及现阶段（当前幕、已去过区域、已接取祈愿、满足解锁条件）可获取的未获得项并标金色边框；后续幕、未到达区域、未接取祈愿的来源隐藏。剧透模式显示全部 46 条且计数不带「还可获取」。
- 新增强化图标目录 `upgrade_icons/`（灰机 wiki 图标 8 张：5 级织针 + 面具碎片 + 丝线轴碎片 + 丝心），分发包一并附带。

### 新增：顶部进度统计条

- 拆分为三项独立口径：
  - **游戏完成度**：直接读取存档 `playerData.completionPercentage`，与游戏内完成度一致；
  - **工具综合**：Boss / 任务 / 收集物 / 跳蚤 / 可装备 / 强化按条目数加权汇总（口径与游戏内公式不同，仅供参考）；
  - **收集物进度**：仅统计 24 项收集物（修正此前把 7/24 误标为「总进度」的口径）。
- 统计条下方列出各栏目分项计数。

### 其他

- 英文界面补齐强化板块、统计条与地图返回按钮文案，强化来源区域名使用英文房间名。
- 分发包文件数 147 → 155（新增 `upgrade_icons/` 8 张图标）。
- 已知限制：强化中的商店购买与穆什卡赠予在存档中无逐项标记，显示为「未确认」；其余与 v0.1.0-beta.2 相同（见下）。

## v0.1.0-beta.2（测试版 / Pre-release）

- 新增 **English UI**：右上角「中 / EN」按钮切换界面语言（默认简体中文）；也可在地址后加 `?lang=en` 直接以英文打开，选择会保存在浏览器本地（`localStorage`）。
- 英文覆盖：Boss 名称 / 区域 / 导语、任务（描述 / 需求 / 奖励）、收集物、装备（描述 / 来源 / 获取引导）、地图标签、导入引导与状态提示等全部界面文本。
- 切换语言不会丢失当前模式、展开状态、所在视图与已导入存档；导入状态提示支持随语言重绘。
- 文档同步：`docs/使用说明.en.md`、`README.en.md` 更新为「界面支持中 / 英双语」；分发包同时附带中英文使用说明。
- 已知限制与 v0.1.0-beta.1 相同（见下）。

## v0.1.0-beta.1（测试版 / Pre-release）

首个对外测试版本。

### 功能

- 本地浏览器解密并解析《空洞骑士：丝之歌》存档 `user1.dat`（AES-256-ECB，不上传、不改写存档）。
- Boss 进度：38 场记录，含主线强制 12 场、可选支线与 2 场 DLC 标注；三幕归属与「下一个主线 Boss」引导；Boss 卡片点击展开灰机 wiki 导语。
- 非剧透 / 剧透双模式：非剧透隐藏 Boss 总数，按当前幕与解锁条件过滤可选支线；剧透显示全部。
- 任务：主线与祈愿支线，完成状态、奖励与收集进度。
- 收集物：24 项状态、逐点拾取状态（已拾取 / 未拾取 / 无法判定）、地图定位；跳蚤按 27 个常规点位统计。
- 可装备：纹章、工具、灵丝技能、工具袋与制作匣的获取引导。
- 存档导入引导：空状态写明两种导入方式与 Windows / macOS 存档位置提示；支持拖拽导入与按钮导入。

### 已知限制

- 跳蚤仅统计 27 个常规点位，另有 3 只特殊跳蚤（巨蚤、克拉特、沃葛）未接入。
- 2 条 DLC Boss 缺图标，蓝血船长缺 wiki 导语。
- 部分本体 Boss 尚未纳入 Boss 表。
- 追寻者之魂（`Snare Soul Swamp Bug`）仍留在收集物列表，属已知归类残留。
- 2 个纹章图标（`Vesticrest`、`Cloakless`）缺失。

### 待补充

- 最低浏览器版本与兼容清单、非 Windows 平台实测情况、作者与联系方式等，详见 `docs/使用说明.md` 第八节。
