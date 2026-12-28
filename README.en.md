# Silksong Progress Tracker

**A local, single-page web tool that shows your *Hollow Knight: Silksong* save progress in the browser.** Import `user1.dat` and see your bosses, quests, collectibles, equipment and upgrades at a glance — no install, no network, no uploads.

![status](https://img.shields.io/badge/status-beta-orange)
![version](https://img.shields.io/badge/version-v0.1.0--beta.6-blue)
![license](https://img.shields.io/badge/license-MIT-green)

> **This is a beta (Pre-release) build**: features and data are still being verified. Bug reports and suggestions are welcome via Issues.

**English** | [简体中文](README.md)

> Note: the tool interface supports **Simplified Chinese (default) and English**. Switch with the 「中 / EN」 toggle at the top right, or open the page with `?lang=en`; your choice is remembered in `localStorage`.

## What it helps you do

- **Find what you missed**: which bosses are still undefeated, which quests are not accepted / not finished, which collectibles are missing, which equipment is still obtainable, and which upgrades can still be collected — all on one page.
- **Avoid spoilers**: the default "No Spoiler" mode only tells you the next main boss and what is already unlocked for the current act, without revealing the total boss count or future content. Switch to "Spoiler" mode to see everything.
- **Know where things are**: every boss has an in-game icon and a wiki description; collectibles link to locations on the map.
- **Share easily**: the whole package is ready to use after unzipping — send it to a friend, they just open the HTML file.

## Features

| Section | What it shows |
|---|---|
| **Boss progress** | 38 boss entries (12 mandatory main-story bosses + optional bosses, with 2 DLC entries marked); act assignment (Acts 1–3); a "next main boss" guide; click a card to expand the wiki description |
| **Quests** | Main quests and wish side quests with completion state, rewards and collection progress |
| **Collectibles** | 44 non-DLC entries = 24 collectibles + 20 wish deliverable items, judged in two classes: one-time collectibles (14 items, permanently counted once obtained) and consumable / deliverable collectibles (30 items, kept as "collected" after being handed in or used, with a separate "handed in / used" tag). Cards show independent tags (collected / holding N / handed in or used / partly picked up / seen but not taken / uncollected); the source page includes a "basis" box and links to the map; all 44 entries use in-game icons from the Huiji wiki. Flea rescue progress counts 27 regular spots |
| **Equipment** | Crests, red / blue / yellow tools, silk skills, tool pouch and crafting kit: what you have and how to get the rest |
| **Upgrades** | Needle upgrades (5 levels with damage per level), 20 mask shards, 18 silk spool fragments and 3 silk hearts — 46 sources in total; collapsible groups with click-to-expand entries showing owned / not owned (every source is determined from save fields or quest records — no "unconfirmed") and a "Locate →" button to jump to the map; No Spoiler mode filters by current act and visited areas |
| **Progress bar** | Top stats bar with three separate readings: game completion (read directly from the save's `completionPercentage`), tool overall (item-weighted across sections, for reference only) and collectible progress (44 collectibles), plus totals for collected / handed in or used / uncollected and a per-section breakdown |
| **Map** | Full map with 41 region labels, zoomable, and room-level focus from upgrade and collectible sources |
| **Two modes** | Default "No Spoiler" (hides the boss total; shows only the next main boss and optional bosses unlocked for the current act; upgrades show only owned entries plus what is obtainable at this stage); switch to "Spoiler" to see everything |
| **Bilingual UI** | Simplified Chinese by default; switch to English with the 「中 / EN」 toggle at the top right, or open with `?lang=en` (remembered in `localStorage`) |

## Download & Usage

1. Open the **Releases** page of this repository and download `silksong-progress-tracker.zip` from the latest beta release.
2. Unzip it and double-click `silksong-tracker.html` (open it in a modern desktop browser such as Chrome or Edge).
3. Import your save `user1.dat`:
   - drag and drop the file anywhere on the page, or
   - click **Import Save** (「导入存档」 in Chinese mode) at the top right and pick the file.
4. Default save location on Windows:
   `C:\Users\<username>\AppData\LocalLow\Team Cherry\Hollow Knight Silksong\<numeric-ID>\user1.dat`
   - Quick way: press `Win+R`, paste `%USERPROFILE%\AppData\LocalLow\Team Cherry\Hollow Knight Silksong`, hit Enter, open the numeric folder (pick the most recently modified one if there are several), then select `user1.dat`.
   - `AppData` is hidden; pasting the path into Explorer's address bar works. `shared.dat` in the same folder is not the main save — do not pick it.

> **Notes**
> - The package does **not** include a save file; bring your own `user1.dat`.
> - `silksong-tracker.html` loads its resources (`map_tiles/`, `boss_icons/`, `collect_icons/`, `equip_icons/`, `upgrade_icons/`, `collectable_locations.json`) via relative paths. Keep them in the same folder — **do not copy the HTML file alone**, or icons and the map will fail to load.
> - Full guide: [`docs/使用说明.en.md`](docs/使用说明.en.md) (English) / [`docs/使用说明.md`](docs/使用说明.md) (Chinese). The package also includes both as `使用说明.md` and `使用说明.en.md`.

### Verify your download

Every Release includes `SHA256SUMS.txt`, and the release notes list the package SHA-256:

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
sha256sum -c SHA256SUMS.txt                 # Linux, in the same folder as the zip
```

If the hash does not match, the file was modified or the download is incomplete — do not use it, download again.

## Privacy & Security

- **Local only**: the save is decrypted (AES-256-ECB) and parsed inside your browser. No network requests, no server, no data leaves your machine.
- **Read-only**: your save file is never saved, modified or overwritten.
- **Works offline**: disconnect the network and it still works.
- **Open source**: all front-end code lives in `silksong-tracker.html` and can be inspected.

## Support & Known Limitations

**Support**: modern desktop browsers (tested on Chrome / Edge). Not verified: mobile browsers, legacy browsers, non-Windows systems (the macOS path hint shown in the UI is for reference only).

**Known limitations**:

- Fleas are counted on **27 regular spots** only; 3 special fleas (Giant Flea, Kratt, Vog) are not wired in yet.
- 2 DLC bosses (Captain Blueblood, Plasmidia) have no in-game icon (placeholder shown); Captain Blueblood has no wiki description yet.
- Some base-game bosses are not in the boss table yet.
- Snare Soul Swamp Bug still appears among the 24 non-quest collectibles and is judged as a consumable collectible (not yet mapped to a wish deliverable).
- 2 crest icons (`Vesticrest`, `Cloakless`) are missing and fall back to category icons.
- Collectible stats exclude DLC content: DLC scene spots (such as `Bay_*` in the Sea of Sorrow) and DLC relics (such as `Ancient Egg`) are not counted among the 44 entries.

## Feedback & Discussion

- **Bug reports**: open a Bug Report under [Issues](../../issues) and include the tool version (e.g. `v0.1.0-beta.6`), browser and version, OS, and reproduction steps.
- **Ideas & discussion**: post in [Discussions](../../discussions).
- ⚠️ **Never upload `user1.dat`, `shared.dat` or other personal save files** to Issues / Discussions, and do not post screenshots containing personal paths.

## FAQ

<details>
<summary>Blank page, or icons and map do not show?</summary>

- Make sure you open it with a modern desktop Chrome / Edge, and that you **unzipped** the package first instead of clicking inside the archive.
- Make sure `map_tiles/`, `boss_icons/`, `collect_icons/`, `equip_icons/`, `upgrade_icons/` and `collectable_locations.json` sit in the same folder as `silksong-tracker.html`.
- If you received the HTML via a chat app, the file may have been rewritten — download again from Releases.
</details>

<details>
<summary>Importing my save does nothing / wrong file name?</summary>

- Drag `user1.dat` into the window, or use 「导入存档」 (Import save) at the top right.
- Pick `user1.dat`, not `shared.dat`.
</details>

<details>
<summary>Is my save uploaded or modified? Any ban risk?</summary>

No. Nothing is uploaded, the save file is not modified, and the tool does not connect to the game or the network — it only reads the file into browser memory for parsing.
</details>

<details>
<summary>Why can't I see all bosses by default?</summary>

That's the default "No Spoiler" mode: it shows the next main boss and what is already unlocked for the current act. Switch to "Spoiler" mode for the full list.
</details>

<details>
<summary>How do I switch the interface to English?</summary>

Use the 「中 / EN」 toggle at the top right (Simplified Chinese is the default), or append `?lang=en` to the page URL. Your choice is remembered in `localStorage`.
</details>

<details>
<summary>Why does a collectible still show "collected" after I handed it in or used it?</summary>

Collectibles are judged in two classes: one-time collectibles (such as the Quill, keys and relics) stay counted permanently once obtained; consumable / deliverable collectibles (such as Mossberry and wish deliverable items) drop to zero after being handed in or used, but the tool records the delivery flag or linked quest completion separately and tags them "handed in / used" instead of misreporting them as uncollected. Open the source page to see the exact basis.
</details>

## Changelog

See [`CHANGELOG.md`](CHANGELOG.md) for the full history (Chinese). Recent versions:

| Version | Highlights |
|---|---|
| **v0.1.0-beta.6** | Fixed equipment tools misjudged as unobtained when their save internal name differs from the display name (e.g. Threefold Pin → `Tri Pin`): added 18 `EQUIP_TOOL_ALIAS` mappings; full-item save equipment 51/79 → 64/79, tool overall 87.2% → 92.0% |
| **v0.1.0-beta.5** | All 44 collectible / wish deliverable entries now use in-game icons: 19 wish-deliverable icons added from the Huiji wiki (`collect_icons/` 24 → 43 files), replacing placeholder glyphs |
| **v0.1.0-beta.4** | Collectibles reworked to 44 non-DLC entries (24 collectibles + 20 wish deliverable items) judged in two classes (one-time / consumable · deliverable), with a separate "handed in / used" tag; all 46 upgrade sources are now determined per item — no "unconfirmed" remains |
| **v0.1.0-beta.3** | New Upgrades section and top stats bar (game completion / tool overall / collectible progress) |
| **v0.1.0-beta.2** | New English UI and the 「中 / EN」 language toggle |
| **v0.1.0-beta.1** | First beta: Boss, Quests, Collectibles and Equipment sections with local save import |

## Repository Layout

```
.
├── silksong-tracker.html          Main app (HTML/CSS/JS all inline, open directly)
├── collectable_locations.json     Collectible location data
├── map_tiles/                     Map tiles (8 files)
├── boss_icons/                    Boss icons
├── collect_icons/                 Collectible and wish-deliverable icons (43 files)
├── equip_icons/                   Equipment icons
├── upgrade_icons/                 Upgrade icons (5 needle levels + mask shard + silk spool fragment + silk heart)
├── docs/
│   ├── 使用说明.md                Full guide (Chinese, bundled in the package)
│   ├── 使用说明.en.md             Full guide (English, bundled in the package)
│   └── RELEASE_NOTES_TEMPLATE.md  Release notes template
├── scripts/build-release.py       Release packager (no third-party dependencies)
├── .github/workflows/release.yml  Auto build & create Release on v* tags or manual run
├── VERSION                        Current version
├── CHANGELOG.md                   Changelog
└── LICENSE                        MIT
```

## Automated Packaging & Release (maintainers)

`.github/workflows/release.yml` runs when:

- a `v*` tag is pushed (e.g. `git tag v0.1.0-beta.6 && git push origin v0.1.0-beta.6`), or
- `workflow_dispatch` is run manually from the Actions tab with a tag name (e.g. `v0.1.0-beta.6`).

It runs `scripts/build-release.py`, uploads the build artifact, and creates a GitHub Release with `silksong-progress-tracker.zip` and `SHA256SUMS.txt` attached. Tags containing `-` (such as `-beta.6`) are automatically marked **Pre-release**.

Local build (Python 3, no third-party dependencies):

```bash
python scripts/build-release.py v0.1.0-beta.6
```

Output goes to `dist/`: package folder, `silksong-progress-tracker.zip`, `SHA256SUMS.txt`, `RELEASE_NOTES.md`. Packaging uses fixed timestamps; compressed bytes may differ slightly across Python/zlib versions, so always verify against the `SHA256SUMS.txt` attached to the matching Release.

## License & Disclaimer

- Licensed under the [MIT License](LICENSE). Fork, open issues and PRs are welcome.
- **Why this exists**: The author built it while playing *Silksong* to check their own save progress locally, without finding a tool that fit. It started as a personal utility made along the way — open-sourcing it for others with the same need is a nice bonus.
- **Possible inaccuracies**: The author **has not finished the game yet**, so the boss, quest, collectible and location data is compiled from personal progress plus community/wiki sources. Expect gaps, misclassifications or unverified entries, and the UI is still being refined. Treat the tool as a helper only and **refer to the in-game display and official information as authoritative**.
- **Use at your own risk**: This tool is provided "as is", without warranties of any kind regarding accuracy, completeness or fitness for a purpose. It only reads your save and never modifies it, but back up `user1.dat` before importing anyway. The author is not liable for any direct or indirect loss arising from using or being unable to use this tool.
- This is an unofficial fan-made tool, not affiliated with Team Cherry. *Hollow Knight: Silksong* and related names and image assets belong to their respective rights holders.
- The repository contains only the tracker code and runtime assets; it does not include the game, decompiled code or personal save files.

---

<a id="support"></a>

## Support

<p align="center">
  <img src="https://img.shields.io/badge/Buy%20the%20big%20fish%20a%20meal-WeChat%20Pay-07C160?style=for-the-badge&logo=wechat&logoColor=white" alt="Buy the big fish a meal">
</p>

If this tool has been useful to you, you are welcome to **buy the hard-working big fish a meal**. Tips are completely voluntary and do not affect any features or updates.

<p align="center">
  <img src="docs/assets/wechat-support.png" alt="WeChat Pay QR code: buy the big fish a meal" width="320">
</p>

<p align="center">Scan with WeChat to send a tip. Thank you for your support!</p>
