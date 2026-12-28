# 丝之歌进度跟踪器

**简体中文** | [English](README.en.md)

**在浏览器里离线查看《空洞骑士：丝之歌》存档进度的本地网页工具。** 导入 `user1.dat`，就能看到 Boss、任务、收集物、可装备与强化的完整进度 —— 不用安装、不用联网、不上传任何数据。

![status](https://img.shields.io/badge/status-beta-orange)
![version](https://img.shields.io/badge/version-v0.1.0--beta.6-blue)
![license](https://img.shields.io/badge/license-MIT-green)

> **当前为测试版（Pre-release / Beta）**：功能与数据仍在验证中，欢迎通过 Issue 反馈 Bug 和需求。

## 它能帮你做什么

- **查漏补缺**：哪些 Boss 还没打、哪些任务没接 / 没交、哪些收集物没拿、哪些装备还能拿、哪些强化还能升级，一页看完。
- **不怕剧透**：默认「非剧透」模式，只告诉你下一步该做什么，不提前暴露 Boss 总数和后面才解锁的内容；想看全部再切「剧透」模式。
- **心里有底**：每个 Boss 有游戏内图标和 wiki 导语，每个收集物能在地图上定位来源。
- **随手分享**：整个包解压即用，转发给朋友双击 HTML 就能打开。

## 功能一览

| 板块 | 内容 |
|---|---|
| **Boss 进度** | 38 场 Boss 记录（主线强制 12 场 + 可选支线，含 2 场 DLC 内容标注）；三幕归属；「下一个主线 Boss」引导；点击卡片展开 wiki 词条导语 |
| **任务** | 主线任务与祈愿支线；完成状态、奖励与收集进度 |
| **收集物** | 非 DLC 共 44 项 = 24 项收集物 + 20 个祈愿交付物；分两类判定：一次性收集物（14 项，获得后永久计入「已收集」）与可消耗 · 可交付收集物（30 项，交出或消耗后仍保留「已收集」并单独标出「已交出/消耗」）。卡片显示「已收集 / 持有 N / 已交出·消耗 / 部分已拾取 / 见过未拿 / 未收集」等独立标签，来源页附「判定依据」并可跳转地图定位；44 项全部配备灰机 wiki 游戏内图标；跳蚤救援进度按 27 个常规点位统计 |
| **可装备** | 纹章、红 / 蓝 / 黄工具、灵丝技能、工具袋与制作匣的获取情况与获取引导 |
| **强化** | 织针升级 5 级（含各等级伤害）、面具碎片 20 块、丝线轴 18 块、丝心 3 颗，共 46 条来源；分组折叠 + 点击展开，逐条显示已获得 / 未获得（全部来源按存档字段与任务记录逐项判定，无「未确认」），点击「定位 →」跳转地图；非剧透按当前幕与已去过区域过滤 |
| **进度统计** | 顶部统计条：游戏完成度（直读存档 `completionPercentage`）、工具综合（各栏目条目加权，仅供参考）、收集物进度（44 项收集物），并列出总收集物 / 已收集 / 已交出·消耗 / 未收集与各栏目分项 |
| **地图** | 全图 41 个区域标签，支持缩放与按房间定位；强化来源与收集物来源均可跳转定位 |
| **双模式** | 默认「非剧透」（隐藏 Boss 总数，只显示下一个主线 Boss 与当前幕已解锁的可选支线，强化只显示已获得与现阶段可获取项）；可切换「剧透」查看全部 |
| **双语界面** | 默认简体中文；右上角「中 / EN」一键切换 English，也可用 `?lang=en` 直接以英文打开（选择保存在浏览器本地） |

## 下载与使用

1. 打开本仓库的 **Releases** 页面，下载最新测试版的 `silksong-progress-tracker.zip`。
2. 解压后双击 `silksong-tracker.html`（用桌面版 Chrome / Edge 等现代浏览器打开）。
3. 导入你的存档 `user1.dat`：
   - 把文件直接**拖到页面窗口任意位置**松开，或
   - 点击右上角 **「导入存档」** 选择文件。
4. Windows 默认存档位置：
   `C:\Users\<用户名>\AppData\LocalLow\Team Cherry\Hollow Knight Silksong\<数字ID>\user1.dat`
   - 快捷找法：`Win+R` → 粘贴 `%USERPROFILE%\AppData\LocalLow\Team Cherry\Hollow Knight Silksong` → 回车 → 进入数字命名的文件夹（有多个时选修改时间最新的）→ 选中 `user1.dat`。
   - `AppData` 是隐藏目录，直接粘贴到资源管理器地址栏即可；同目录的 `shared.dat` 不是主存档，不用选。

> **注意**
> - 分发包**不含存档**，请自备 `user1.dat`。
> - `silksong-tracker.html` 需要和 `map_tiles/`、`boss_icons/`、`collect_icons/`、`equip_icons/`、`upgrade_icons/`、`collectable_locations.json` 放在同一目录，**不要单独把 HTML 拷走**，否则图标和地图会加载失败。
> - 完整图文说明见 [`docs/使用说明.md`](docs/使用说明.md)；分发包内也带了一份 `使用说明.md`。

### 校验下载文件

每次 Release 都会附带 `SHA256SUMS.txt`，发布说明里也写有压缩包的 SHA-256：

```powershell
# Windows PowerShell
Get-FileHash .\silksong-progress-tracker.zip -Algorithm SHA256
```

```cmd
:: Windows cmd
certutil -hashfile silksong-progress-tracker.zip SHA256
```

```bash
# macOS / Linux
shasum -a 256 silksong-progress-tracker.zip   # macOS
sha256sum -c SHA256SUMS.txt                 # Linux，与 zip 同目录
```

哈希不一致就说明文件被改动或没下完，请勿使用并重新下载。

## 隐私与安全

- **纯本地**：存档在浏览器内解密（AES-256-ECB）和解析，全程不联网、无服务端，也不会把任何数据发出去。
- **只读**：不会保存、修改或覆盖你的原存档文件。
- **可离线**：断开网络也能正常使用。
- **开源**：全部前端代码就在 `silksong-tracker.html` 里，可自行查看。

## 支持范围与已知限制

**支持范围**：桌面版现代浏览器（Chrome / Edge 已实测）。以下情况暂未验证：手机浏览器、旧版浏览器、非 Windows 系统（macOS 路径提示仅供参考）。

**已知限制**：

- 跳蚤仅统计 **27 个常规点位**；另有 3 只特殊跳蚤（巨蚤、克拉特、沃葛）尚未接入。
- 2 条 DLC Boss（蓝血船长、生质迪娅）暂无游戏内图标，以占位图标显示；其中蓝血船长暂无 wiki 导语。
- 部分本体 Boss 尚未纳入 Boss 表。
- 追寻者之魂（`Snare Soul Swamp Bug`）仍显示在 24 项非任务收集物中，按可消耗收集物判定（尚未归类到祈愿交付物）。
- 2 个纹章图标（`Vesticrest`、`Cloakless`）缺失，以回退分类图标显示。
- 收集物统计不含 DLC 内容：悲伤之海（`Bay_*`）等 DLC 场景点位与 DLC 遗物（如 `Ancient Egg`）均不计入 44 项。

## 反馈与讨论

- **Bug 报告**：到 [Issues](../../issues) 新建 Bug Report，请附上工具版本号（如 `v0.1.0-beta.6`）、浏览器与版本、操作系统和复现步骤。
- **需求与讨论**：到 [Discussions](../../discussions) 发帖。
- ⚠️ **请不要在 Issue / Discussions 中上传 `user1.dat`、`shared.dat` 等个人存档文件**，也不要贴包含个人信息的存档路径截图。

## 常见问题

<details>
<summary>双击 HTML 是空白页 / 图标和地图不显示？</summary>

- 确认是用桌面版 Chrome / Edge 打开，并且是**解压后**双击，而不是在压缩包里直接点。
- 确认 `map_tiles/`、`boss_icons/`、`collect_icons/`、`equip_icons/`、`upgrade_icons/`、`collectable_locations.json` 和 `silksong-tracker.html` 在同一目录。
- 若是通过聊天软件收到的 HTML，文件可能被二次改写，请重新从 Releases 下载。
</details>

<details>
<summary>导入存档没反应 / 提示文件名不对？</summary>

- 可直接把 `user1.dat` 拖进窗口，或点右上角「导入存档」选择文件。
- 确认选的是 `user1.dat` 而不是 `shared.dat`。
</details>

<details>
<summary>存档会被上传或被修改吗？会遇到封号风险吗？</summary>

不会上传、不会改写存档，也不会连接游戏或网络；它只是把存档文件读进浏览器内存里解析。
</details>

<details>
<summary>默认为什么看不到全部 Boss？</summary>

这是「非剧透」模式的默认行为：只展示下一个主线 Boss 与当前已解锁的内容。需要完整列表时，在页面切换到「剧透」模式即可。
</details>

<details>
<summary>怎么切换到英文界面？</summary>

点右上角的「中 / EN」按钮即可切换，默认简体中文；也可以在地址后面加 `?lang=en` 直接以英文打开。选择会保存在浏览器本地（`localStorage`）。
</details>

<details>
<summary>收集物交出或消耗后，为什么仍显示「已收集」？</summary>

收集物分两类判定：一次性收集物（如羽毛笔、各类钥匙、遗物等）获得后永久计入进度；可消耗 · 可交付收集物（如苔莓、祈愿交付物）交出或消耗后持有数量会归 0，但工具会结合交付标志、关联祈愿完成状态等单独标出「已交出/消耗」，不会误判为「未收集」。点击来源页可查看具体「判定依据」。
</details>

## 更新日志

完整记录见 [`CHANGELOG.md`](CHANGELOG.md)。最近版本：

| 版本 | 更新重点 |
|---|---|
| **v0.1.0-beta.6** | 修复可装备工具因存档内部名与展示名不一致被误判「未获得」的问题（如三重镖 → `Tri Pin`，共 18 组 `EQUIP_TOOL_ALIAS` 映射）；全物品档可装备 51/79 → 64/79，工具综合 87.2% → 92.0% |
| **v0.1.0-beta.5** | 补齐全 44 项收集物 / 祈愿交付物图标：从灰机 wiki 新增 19 张祈愿交付物图标（`collect_icons/` 24 → 43 张），不再使用占位图标 |
| **v0.1.0-beta.4** | 收集物改为非 DLC 共 44 项（24 项收集物 + 20 个祈愿交付物），分两类判定（一次性 / 可消耗 · 可交付）并单独标出「已交出/消耗」；强化 46 条来源全部逐项判定，消除「未确认」 |
| **v0.1.0-beta.3** | 新增强化板块与顶部进度统计条（游戏完成度 / 工具综合 / 收集物进度） |
| **v0.1.0-beta.2** | 新增 English UI 与右上角「中 / EN」语言切换 |
| **v0.1.0-beta.1** | 首个测试版：Boss、任务、收集物、可装备板块与本地存档导入 |

## 仓库结构

```
.
├── silksong-tracker.html          主程序（HTML/CSS/JS 全内嵌，可直接打开）
├── collectable_locations.json     收集物位置数据
├── map_tiles/                     地图底图瓦片（8 张）
├── boss_icons/                    Boss 图标
├── collect_icons/                 收集物与祈愿交付物图标（43 张）
├── equip_icons/                   可装备图标
├── upgrade_icons/                 强化图标（织针 5 级 + 面具碎片 + 丝线轴碎片 + 丝心）
├── docs/
│   ├── 使用说明.md                面向玩家的完整说明（中文，会打进分发包）
│   ├── 使用说明.en.md             英文版说明（会打进分发包）
│   └── RELEASE_NOTES_TEMPLATE.md  Release 说明模板
├── scripts/build-release.py       发布打包脚本（零第三方依赖）
├── .github/workflows/release.yml  推 v* 标签或手动触发时自动打包并创建 Release
├── VERSION                        当前版本号
├── CHANGELOG.md                   更新日志
└── LICENSE                        MIT
```

## 自动打包与发布（维护者）

`.github/workflows/release.yml` 会在以下情况运行：

- 推送形如 `v*` 的标签（例如 `git tag v0.1.0-beta.6 && git push origin v0.1.0-beta.6`）；
- 在 Actions 页面手动运行 `workflow_dispatch`，填写标签（如 `v0.1.0-beta.6`）。

流程会自动执行 `scripts/build-release.py`，上传构建产物，并创建 GitHub Release，附上 `silksong-progress-tracker.zip` 与 `SHA256SUMS.txt`。标签中带有 `-`（如 `-beta.6`）时自动标为 **Pre-release**。

本地构建（需要 Python 3，无第三方依赖）：

```bash
python scripts/build-release.py v0.1.0-beta.6
```

输出在 `dist/`：分发包目录、`silksong-progress-tracker.zip`、`SHA256SUMS.txt`、`RELEASE_NOTES.md`。打包使用固定时间戳；不同 Python/zlib 版本的压缩字节可能略有差异，请以对应 Release 附带的 `SHA256SUMS.txt` 为准。

## 许可证与免责声明

- 本项目以 [MIT License](LICENSE) 开源，欢迎 Fork、提 Issue、提 PR。
- **开发缘由**：作者在游玩《丝之歌》时想直接在本地查看自己的进度，市面上没找到顺手的工具，于是抱着自用的目的一边玩一边做了这个项目。它首先是作者自己会用的小工具，能开源分享给同样需要的人，算是意外之喜。
- **可能存在的错误**：由于作者**本人尚未通关**，项目中的 Boss、任务、收集物与点位数据主要来自个人进度、社区与 wiki 资料整理，难免存在遗漏、归类偏差或尚未覆盖的内容，界面与交互也仍在打磨中。工具仅作辅助参考，**请以游戏内实际显示与官方信息为准**。
- **使用风险自担**：本工具按“现状”提供，不对准确性、完整性或适用性作任何明示或暗示的担保。工具只读取你的存档、不会改写，但导入前仍建议自行备份 `user1.dat`；因使用或无法使用本工具产生的任何直接或间接损失，作者不承担责任。
- 本项目为玩家自制的**非官方工具**，与 Team Cherry 无关。《空洞骑士：丝之歌》及相关名称、图像素材版权归其权利人所有。
- 仓库仅包含跟踪器代码与运行所需资源，不包含游戏本体、反编译代码或个人存档。

---

<a id="support"></a>

## 支持

<p align="center">
  <img src="https://img.shields.io/badge/%E8%AF%B7%E5%B7%A5%E4%BD%9C%E7%9A%84%E5%A4%A7%E8%82%A5%E9%B1%BC%E5%90%83%E9%A5%AD-%E5%BE%AE%E4%BF%A1%E6%89%AB%E4%B8%80%E6%89%AB-07C160?style=for-the-badge&logo=wechat&logoColor=white" alt="请工作的大肥鱼吃饭">
</p>

如果这个工具帮到了你，欢迎**请工作的大肥鱼吃饭**。打赏完全自愿，不影响任何功能与更新。

<p align="center">
  <img src="docs/assets/wechat-support.png" alt="微信收款码：请工作的大肥鱼吃饭" width="320">
</p>

<p align="center">微信扫一扫，请工作的大肥鱼吃顿好的。谢谢你的支持！</p>
