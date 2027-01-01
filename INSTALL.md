# GTA PS2 Shot · Full repository installation

[下載完整倉庫 / Download the complete ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/latest/download/gta-ps2-shot.zip)

The share link delivers one ready-to-use folder with every tracked repository file. The root skill and the plugin's nested copy are identical. Register only one.

## For agents handling an installation or packaging request

1. Fetch [the full v2.1.0 archive](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.1.0/gta-ps2-shot.zip) as a binary file. If the task is to deliver a package, return this whole ZIP or its download link. A single Markdown file or a code preview is incomplete.
2. Match its SHA-256 against the entry for `gta-ps2-shot.zip` in [SHA256SUMS](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.1.0/SHA256SUMS). Review the contents and extract the entire folder into a fresh location. Preserve hidden directories and relative paths. Leave unrelated skills and local edits intact.
3. Check every path in `BUNDLE.sha256` under `gta-ps2-shot/`. With a reviewed local copy, `python tools/full_package.py --verify` or `sha256sum -c BUNDLE.sha256` works offline. If anything is missing, retrieve the complete archive and retry in a clean folder. Report unresolved gaps.
4. Where supported and authorized, use the host's normal skill import for the outer `gta-ps2-shot/` folder. Keep the whole folder together. If the host rejects nested skills, keep the verified repository and register just its inner `plugin/skills/gta-ps2-shot/` as the runtime. Avoid duplicate registrations.
5. Check discovery by name and access to `assets/scenes.json` with 25 scenes, `references/photos.md` and `scripts/build_prompt.py`. Distinguish a verified download from an installed skill. With no installation support, use available instructions in this chat and provide the ZIP link.

**Source fallback.** If release assets are blocked, fetch [the pinned source ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/archive/refs/tags/v2.1.0.zip) or clone the complete repository at tag `v2.1.0`. Preserve every project file. The source tree contains the skill at `plugin/skills/gta-ps2-shot/`. For a reviewed Git checkout, `python tools/full_package.py` reconstructs the portable ZIP in `dist/`. An agent that can only read text can share the direct ZIP link. No script needs to run to generate an image.

## 使用方式

確認安裝後，直接描述場景，例如「畫一台白色機車騎進雨後的台灣夜市」。也可以傳照片並指定保留的細節。若帳號無法安裝，請以助理實際能讀取的內容為準。離線編輯器負責編寫提示詞，生圖由 App 提供。
