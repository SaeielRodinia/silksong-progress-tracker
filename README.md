# 丝之歌进度跟踪器

> 本地浏览器运行的《空洞骑士：丝之歌》存档进度查看工具。导入 `user1.dat` 即可离线查看 Boss、任务、收集物与可装备进度。
>
> 当前状态：**测试版（Pre-release / Beta）**，功能与数据仍在验证中，欢迎反馈 bug 与需求。

## 功能

- **Boss 进度**：38 场 Boss 记录（主线强制 12 场、可选支线与 2 场 DLC 内容标注），支持三幕归属、「下一个主线 Boss」引导；点击卡片可展开灰机 wiki 词条导语。
- **任务**：主线任务与祈愿支线，显示完成状态、奖励与收集进度。
- **收集物**：24 项收集物状态、逐点地图拾取状态（已拾取 / 未拾取 / 无法判定）与地图定位；跳蚤救援进度按 27 个常规点位统计。
- **可装备**：纹章、红 / 蓝 / 黄工具、灵丝技能、工具袋与制作匣的获取情况与引导。
- **双模式**：默认「非剧透」模式（隐藏 Boss 总数，只提示下一个主线 Boss 与当前幕已解锁的可选支线）；可切换「剧透」模式查看全部。
- **纯本地**：存档在浏览器内解密（AES-256-ECB），不上传任何数据、不修改原存档；无需安装、无需联网。

## 适用场景

- 玩家查漏补缺：未击败 Boss、未接取 / 未完成任务、未收集物品与可获取装备。
- 怕剧透的玩家：只看当前应关注的主线目标与已解锁内容。
- 测试者验收：存档导入、四大板块、模式切换、Boss 详情展开、来源页与地图定位、装备详情等。
- 社区压缩转发：整个分发包目录可直接分享，接收方解压后双击 HTML 即可。

## 下载与使用（测试者）

1. 前往本仓库的 **Releases** 页面，下载最新测试版附件 `丝之歌进度跟踪器-分发包.zip`（Pre-release 标签）。
2. 解压后双击 `silksong-tracker.html`（桌面现代浏览器，如 Chrome / Edge）。
3. 导入存档 `user1.dat`：
   - 把文件直接**拖到页面窗口任意位置**松开；或
   - 点击右上角**「导入存档」**选择文件。
4. Windows 存档默认位置：`C:\Users\<用户名>\AppData\LocalLow\Team Cherry\Hollow Knight Silksong\<数字ID>\user1.dat`
   - 快捷找法：`Win+R` → 粘贴 `%USERPROFILE%\AppData\LocalLow\Team Cherry\Hollow Knight Silksong` → 回车 → 进入数字命名的文件夹（多个时选修改时间最新的）→ 选中 `user1.dat`。
5. 完整说明与测试步骤见包内 `使用说明.md`（仓库内：`docs/使用说明.md`）。

> 分发包不包含测试存档，请自备 `user1.dat`。请不要把个人存档上传到 Issue / Discussions。

### 校验哈希

每次 Release 都会附带 `SHA256SUMS.txt`，并在 Release 说明里写出压缩包的 SHA-256。下载后建议校验：

Windows PowerShell：
```powershell
Get-FileHash .\丝之歌进度跟踪器-分发包.zip -Algorithm SHA256
```
或 cmd：
```cmd
certutil -hashfile 丝之歌进度跟踪器-分发包.zip SHA256
```
macOS / Linux：
```bash
shasum -a 256 丝之歌进度跟踪器-分发包.zip   # macOS
sha256sum -c SHA256SUMS.txt                 # Linux（与 zip 同目录）
```
若哈希与 Release 说明或 `SHA256SUMS.txt` 不一致，说明文件可能被改动或下载不完整，请勿使用并重新下载。

## 反馈与需求

- **Bug 报告**：在 [Issues](../../issues) 新建 Bug Report 表单，请附上发布版本号（如 `v0.1.0-beta.1`）、浏览器与版本、操作系统、复现步骤；**不要上传个人存档**。
- **需求与讨论**：在 [Discussions](../../discussions) 发帖（需要仓库启用 Discussions）。
- 已知限制与待补充信息见 `docs/使用说明.md` 第七、八节。

## 仓库结构

```
.
├── silksong-tracker.html      主程序（HTML/CSS/JS 全内嵌，可直接打开）
├── collectable_locations.json 收集物位置数据
├── map_tiles/                 地图底图瓦片（8 张）
├── boss_icons/                Boss 图标
├── collect_icons/             收集物图标
├── equip_icons/               可装备图标
├── docs/
│   ├── 使用说明.md            面向测试者的说明（会打进分发包）
│   └── RELEASE_NOTES_TEMPLATE.md  Release 说明模板
├── scripts/build-release.py   打包脚本（生成目录、zip、SHA256SUMS、Release Notes）
├── .github/workflows/release.yml 推送 v* 标签或手动触发时自动打包并创建 Release
├── VERSION                    当前版本号（默认 v0.1.0-beta.1）
├── CHANGELOG.md
└── LICENSE
```

## 自动打包与发布（GitHub Actions）

`.github/workflows/release.yml` 在以下情况运行：

- 推送形如 `v*` 的标签（例如 `git tag v0.1.0-beta.1 && git push origin v0.1.0-beta.1`）；
- 在 Actions 页面手动运行 `workflow_dispatch`，填写标签（如 `v0.1.0-beta.2`）。

流程会自动执行 `scripts/build-release.py`，上传构建产物 artifact，并创建 GitHub Release、附上 `丝之歌进度跟踪器-分发包.zip` 与 `SHA256SUMS.txt`。标签中含有 `-`（如 `-beta.1`）时自动标记为 **Pre-release**。

本地构建（需 Python 3，无第三方依赖）：
```bash
python scripts/build-release.py v0.1.0-beta.1
```
输出在 `dist/`：分发包目录、zip、`SHA256SUMS.txt`、`RELEASE_NOTES.md`。

## 说明与免责

- 本项目为玩家自制的非官方工具，与 Team Cherry 无关；《空洞骑士：丝之歌》及相关名称、图像素材版权归其权利人所有。仓库仅包含跟踪器代码与运行所需资源，不包含游戏本体或反编译代码。
- 工具在浏览器本地解密存档，不会上传数据，也不会修改存档文件。
- 许可证见 [LICENSE](LICENSE)（当前为 MIT）。
