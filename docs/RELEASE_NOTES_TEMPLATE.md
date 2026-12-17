## 丝之歌进度跟踪器 {{VERSION}}

{{PRERELEASE_LABEL}}

### 下载

- `{{ZIP_NAME}}`（解压后双击 `silksong-tracker.html` 即可使用）
- `SHA256SUMS.txt`

### 校验哈希（SHA-256）

```text
{{SHA256}}
```

Windows PowerShell：`Get-FileHash .\{{ZIP_NAME}} -Algorithm SHA256`
macOS：`shasum -a 256 {{ZIP_NAME}}`
Linux：`sha256sum -c SHA256SUMS.txt`

若哈希不一致，说明文件被改动或下载不完整，请勿使用并重新下载。

### 本版说明

- 本地浏览器解密 `user1.dat`，离线可用、不上传、不改写存档。
- 四大板块：Boss 进度 / 任务 / 收集物 / 可装备；非剧透与剧透双模式。
- 界面支持 **简体中文 / English** 切换（右上角「中 / EN」或地址加 `?lang=en`，选择会保存在浏览器本地）。
- 详细使用说明见压缩包内 `使用说明.md`（中文）与 `使用说明.en.md`（English），更新记录见 `CHANGELOG.md`。

### 反馈

- Bug：请使用 Bug Report Issue 模板，附上版本号、浏览器与操作系统、复现步骤；**不要上传个人存档**。
- 需求与讨论：欢迎在 Discussions 发帖。

### 已知限制

- 跳蚤仅统计 27 个常规点位（另有 3 只特殊跳蚤未接入）。
- 2 条 DLC Boss 缺图标，蓝血船长缺 wiki 导语。
- 部分本体 Boss 尚未纳入 Boss 表。
- 追寻者之魂仍在收集物列表（归类残留）；2 个纹章图标缺失。
