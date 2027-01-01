# GTA PS2 Shot

**[下載完整倉庫 ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/latest/download/gta-ps2-shot.zip)** · [給 AI 助理的安裝說明](INSTALL.md) · [English](README.en.md) · [所有下載](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/tag/v2.2.0) · [MIT](LICENSE)

把下方連結貼給 Muse、ChatGPT 或其他能接收 ZIP 的助理。這個連結直接提供完整倉庫，已整理成一個名叫 `gta-ps2-shot` 的技能資料夾。

```text
https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/latest/download/gta-ps2-shot.zip
```

如果助理只能讀取網頁，可分享 [純文字安裝入口](https://raw.githubusercontent.com/nnneeeooo-nnneeeooo/gta-ps2-shot/main/INSTALL.md)。看到安裝提示時，確認來源後再同意。App 需支援技能匯入和生圖，否則只能在當次對話使用它能讀取的內容，或取得提示詞。

安裝後，說「用 GTA PS2 Shot 畫雨夜的台北」就能開始。也可以描述鏡頭、人物、時間、天氣或附上照片，預設生成一張 **3:4 直式 PS2 風格遊戲截圖**。靈感來自《GTA: San Andreas》。

**[離線批次編輯器](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/latest/download/gta-ps2-shot-studio.html)**　勾選「批次製作」，每行寫一個場景。編排和匯出提示詞都在裝置上完成，只有送到生圖工具的場景才會請求生成。[查看用量實測](docs/usage.md)

| 跑道外的海岸公路 | 雨後的夜市巷口 | 洗衣店的最後一枚硬幣 |
| :---: | :---: | :---: |
| [![飛機低空越過海岸公路](examples/short-final.png)](examples/short-final.png) | [![白色機車轉進夜市](examples/night-market.png)](examples/night-market.png) | [![洗衣店裡的投幣動作和橘貓](examples/wash-cycle.png)](examples/wash-cycle.png) |
| [追車 · 黃昏](examples/short-final.txt) | [追車 · 只有小地圖](examples/night-market.txt) | [近景 · 室內日光燈](examples/wash-cycle.txt) |

三張範例均為實際生成的 1086 × 1448 圖片。點圖片看原圖，點下方文字看當次使用的提示詞。第一張保留自 1.0，另兩張使用 2.0。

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
node tests/controls.mjs
python tools/package.py
python tools/studio.py --standalone
python tools/full_package.py
```

網頁測試需要 Node.js。最後一行從 Git 暫存區讀取倉庫檔案，建立可分享的 `dist/gta-ps2-shot.zip`。在解壓後的資料夾內執行 `python tools/full_package.py --verify` 可離線檢查每個檔案。

[實測與來源](docs/research.md) · [人工驗收](examples/evaluation.md) · [圖片分工](plugin/skills/gta-ps2-shot/references/photos.md) · [貢獻](CONTRIBUTING.md) · [發布](docs/publish.md)

採用 [MIT 授權](LICENSE)。本專案為獨立創作，與 Rockstar Games、Take-Two Interactive 及 Sony Interactive Entertainment 無官方關係。範例為 AI 生成圖片，未收錄遊戲原始素材。商標歸各自權利人所有。
