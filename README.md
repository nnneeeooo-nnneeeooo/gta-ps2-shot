# GTA PS2 Shot

[English](README.en.md) · [下載 v2.0.0](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/tag/v2.0.0) · [安裝](#安裝) · [研究筆記](docs/research.md) · [MIT](LICENSE)

輸入一句場景，或附上一張照片，生成一張 **3:4 直式 PS2 風格遊戲截圖**。靈感來自《GTA: San Andreas》。可直接生圖，也能只輸出提示詞。

| 跑道外的海岸公路 | 雨後的夜市巷口 | 洗衣店的最後一枚硬幣 |
| :---: | :---: | :---: |
| [![飛機低空越過海岸公路](examples/short-final.png)](examples/short-final.png) | [![白色機車轉進夜市](examples/night-market.png)](examples/night-market.png) | [![洗衣店裡的投幣動作和橘貓](examples/wash-cycle.png)](examples/wash-cycle.png) |
| [追車 · 黃昏](examples/short-final.txt) | [追車 · 只有小地圖](examples/night-market.txt) | [近景 · 室內日光燈](examples/wash-cycle.txt) |

三張範例均為實際生成的 1086 × 1448 圖片。點圖片看原圖，點下方文字看當次使用的提示詞。第一張保留自 1.0，另兩張使用 2.0。

## 貼給 Muse 或 ChatGPT

複製這段到 App 的對話框。看到安裝提示時，確認來源與內容後再同意。

```text
請幫我安裝 GTA PS2 Shot v2.0.0，保留整個技能資料夾，裝好後確認能找到它。
https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/tree/v2.0.0/plugin/skills/gta-ps2-shot
如果無法永久安裝，請告訴我，並在這次對話中先套用它。
```

裝好後，直接說「用 GTA PS2 Shot 畫雨夜的台北」就能開始。你也可以寫清楚每個細節，或直接附上照片。

若 App 讀不到 GitHub，可下載 [完整技能 ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.0.0/gta-ps2-shot-skill-v2.0.0.zip)，交給支援匯入技能的 App。能否儲存技能和直接生圖取決於帳號與 App 功能。只有文字功能時會提供生圖提示詞。

[全部下載與用法](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/tag/v2.0.0) · [外掛 ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.0.0/gta-ps2-shot-plugin-v2.0.0.zip) · [單檔離線編輯器](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.0.0/gta-ps2-shot-studio.html)

## 先試這三句

**文字生圖**

> @gta-ps2-shot 雨剛停，穿綠色風衣的騎士騎著白色機車轉進台灣夜市。鏡頭跟在車後，左下角只留小地圖。

**照片轉換**

> @gta-ps2-shot 圖一是兩人在捷運站的合照，圖二只參考材質和陰影。保留衣服、站位、冷白色燈光及「南京復興」四個字。不要加入其他乘客。

**只要文字**

> @gta-ps2-shot 只給原版三行英文提示詞。黃昏時，從行人天橋往下看，機場圍牆外停著兩部黃色計程車，街上沒有人。

生圖由所在平台提供。沒有生圖工具時，技能會交付提示詞。照片模式需要在支援圖片輸入和編輯的工具附上參考圖。

## 安裝

已安裝者可在 ChatGPT 用 `@` 選取技能，在 Codex CLI 或編輯器用 `$gta-ps2-shot`。新使用者可選下方一種方式。

### 從 GitHub 安裝

在支援外掛的 Codex CLI 執行以下指令。

```sh
codex plugin marketplace add nnneeeooo-nnneeeooo/gta-ps2-shot --ref main
codex plugin add gta-ps2-shot@ps2-shots
codex plugin list --marketplace ps2-shots
```

### 從本機安裝

下載並解壓縮整份專案，在根目錄執行 `codex plugin marketplace add .`，再執行上面後兩行。若只需要技能，將整個 [gta-ps2-shot](plugin/skills/gta-ps2-shot/) 資料夾複製到專案的 `.agents/skills/` 或個人的 `~/.agents/skills/`，保留腳本和資源。避免重複安裝同名技能。

## 不用寫程式

下載完整專案後，在瀏覽器開啟根目錄的 [studio.html](studio.html)。選擇 25 個場景之一或自行輸入，調整鏡頭、光線、天氣及介面，再複製或匯出文字。左側圖片是固定範例。離線編輯器不會上傳照片、呼叫生圖服務或要求 API 金鑰。

## 命令列

在根目錄用 Python 3.11 以上版本執行，只用標準函式庫。在 macOS 或 Linux 可用 `python3`，Windows 可用 `py -3`。

```sh
python shot.py --list
python shot.py --example night-market --light night --weather after-rain --overlay map
python shot.py --example wash-cycle --light interior
python shot.py "Two taxis outside an airport at dusk." --classic
python shot.py "兩位旅客走過車站入口" --sign "南京復興" --keep "兩個人" --reference scene-style --json
python shot.py --batch examples/requests.jsonl > prompts.jsonl
```

| 選項 | 用途 |
| --- | --- |
| `--classic` | 套用[原版三行](plugin/skills/gta-ps2-shot/assets/classic.txt)，僅整理原文空格與標點。鏡頭等細節請直接寫進場景。 |
| `--camera` | `auto`、`follow`、`chase`、`first-person`、`fixed`、`portrait`、`passenger`、`overhead` |
| `--light` | 依場景、黎明、正午、日落、藍調時刻、夜晚、室內日光燈 |
| `--weather` | 依場景、晴天、下雨、雨後、霧、沙塵 |
| `--overlay` | `off` 無介面、`map` 只有小地圖、`on` 小地圖與血條、`full` 完整介面。保留舊版 `--hud` 作為 `on` 的簡寫。 |
| `--capture` | `clean` 乾淨畫面、`composite` 複合訊號、`crt` 映像管效果 |
| `--reference` | `none` 純文字、`restyle` 原圖重繪、`identity` 保留人物換景、`scene-style` 場景＋風格、`subject-scene` 人物＋場景 |
| `--sign`、`--keep`、`--exclude` | 指定招牌原文、必留細節和排除內容。招牌和遊戲介面分開控制。 |
| `--json`、`--batch` | 單筆輸出 JSON 或批次讀取 [JSON Lines](examples/requests.jsonl)。批次每一行是一張獨立構圖，錯誤會標出行號。 |

離線工具保留輸入的語言。若文字已經指定時間或天氣，使用預設的 `scene` 以免衝突。執行 `python shot.py --help` 查看參數。用 `-` 從標準輸入讀取外部文字，避免將未檢查的輸入直接拼進 shell 指令。輸出中的 `reference_count` 提醒使用者還要在圖片編輯器附上幾張圖。

## 開發

```sh
python -m unittest discover -s tests -v
python tools/studio.py --check
node tests/studio.mjs
python tools/package.py
python tools/studio.py --standalone
```

前兩行與打包工具只需要 Python。第三行用 Node.js 驗證網頁與命令列的輸出一致。打包結果在 `dist/`，內含技能 ZIP、外掛 ZIP、兩份 ZIP 的校驗碼和內嵌原圖的單檔編輯器。

[實測與來源](docs/research.md) · [人工驗收](examples/evaluation.md) · [圖片分工](plugin/skills/gta-ps2-shot/references/photos.md) · [貢獻](CONTRIBUTING.md) · [發布](docs/publish.md)

採用 [MIT 授權](LICENSE)。本專案為獨立創作，與 Rockstar Games、Take-Two Interactive 及 Sony Interactive Entertainment 無官方關係。範例為 AI 生成圖片，未收錄遊戲原始素材。商標歸各自權利人所有。
