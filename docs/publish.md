# GTA PS2 Shot 發布指南

使用者請前往 [v2.0.0 下載頁](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/tag/v2.0.0)，直接複製安裝訊息。以下步驟供維護者在自己的新倉庫重建發行版。已發布的版本請保留原標籤和檔案，後續更新使用新版本號。

建議專案名稱為 `gta-ps2-shot`，說明可使用下方文字。

> A 3:4 PS2-era gameplay screenshot skill with a standalone, offline image prompt builder.

專案已附 MIT 授權、繁體中文與英文說明、可安裝的外掛、測試、範例圖和 GitHub Actions。發布前確認授權署名、Git 提交身分、範例圖片與預計公開的帳號。以下指令適用於新專案，選擇一種起點即可。

## 1. 準備專案

### 從原始碼 ZIP 開始

先解壓縮，再進入包含 `README.md`、`.agents/`、`.github/`、`plugin/` 與 `shot.py` 的目錄。確認這是單獨的資料夾，沒有放在另一個 Git 專案裡。依序執行以下指令，檢查暫存清單後再提交。

```sh
git init -b main
git add .
git diff --cached --stat
git commit -m "Release GTA PS2 Shot 2.0.0"
git tag v2.0.0
```

### 從 Git Bundle 開始

此檔保留版本歷史、`main` 分支與 `v2.0.0` 標籤。在檔案所在目錄執行。將本機來源命名為 `bundle`，以保留 `origin` 給 GitHub。

```sh
git clone --origin bundle --branch main gta-ps2-shot-v2.0.0.bundle gta-ps2-shot
cd gta-ps2-shot
git tag --list
```

### 已有本機 Git 專案

若已有提交紀錄，直接進行下方檢查。先以 `git remote -v` 確認是否已有 `origin`。若已指向正確的 GitHub 倉庫，跳過建立新倉庫的步驟，依原有流程推送。

## 2. 檢查內容並打包

```sh
python -m unittest discover -s tests -v
python tools/studio.py --check
node tests/studio.mjs
python tools/package.py
python tools/studio.py --standalone
(cd dist && sha256sum gta-ps2-shot-studio.html >> SHA256SUMS && sha256sum --check SHA256SUMS)
git status --short
git ls-files
```

上方的校驗指令使用 Linux 的 Bash 和 `sha256sum`，也可直接使用 GitHub Actions 的打包產物。確認測試通過、工作目錄乾淨、清單含隱藏的 `.agents/plugins/marketplace.json` 和 `.github/workflows/checks.yml`，沒有私人識別資料、金鑰或未授權素材。發行檔在 `dist/`，不會由預設的 `git add .` 加入。

## 3. 建立公開倉庫

在本機備妥 Git 和 GitHub CLI。執行 `gh auth status` 確認登入身分，尚未登入時用 `gh auth login`。以下第一行會在登入的個人帳號建立公開倉庫並上傳程式碼。若要放在組織底下，將倉庫名稱改成組織和專案的完整路徑。

```sh
gh repo create gta-ps2-shot --public --source=. --remote=origin --push --description "A 3:4 PS2-era gameplay screenshot skill with an offline prompt builder."
git push origin v2.0.0
gh repo view --web
```

若同名倉庫已存在，先檢查擁有者和內容。不要用強制推送覆蓋現有歷史。倉庫開啟後，確認首頁圖片與中英文連結正常，並在 Actions 查看測試結果。此專案的工作流程只會執行測試及存放打包成果，不會自行建立公開發行版本。

## 4. 選用的下載頁面

要讓使用者直接下載精簡版技能或外掛，可在測試通過後執行下方命令。這會公開發布帶有兩個 ZIP、單檔編輯器和校驗碼的版本。

```sh
gh release create v2.0.0 dist/gta-ps2-shot-skill-v2.0.0.zip dist/gta-ps2-shot-plugin-v2.0.0.zip dist/SHA256SUMS dist/gta-ps2-shot-studio.html --verify-tag --title "GTA PS2 Shot 2.0.0" --notes-file docs/releases/v2.0.0.md
```

| 檔案 | 內容 |
| --- | --- |
| `gta-ps2-shot-skill-v2.0.0.zip` | 一個同名技能資料夾，內有完整指令、模板、設定、範例與腳本。 |
| `gta-ps2-shot-plugin-v2.0.0.zip` | 根目錄為 `plugin.json`、`LICENSE` 和 `skills/`，供支援此外掛格式的工具使用。 |
| `gta-ps2-shot-studio.html` | 可離線使用的單檔編輯器，含三張原圖。 |
| `SHA256SUMS` | 兩個 ZIP 和單檔編輯器的 SHA-256 雜湊值。 |

## 參考文件

- [Agent Skills 格式規範](https://agentskills.io/specification)
- [OpenAI 技能安裝與呼叫](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI 外掛與來源設定](https://developers.openai.com/plugins/build/plugins)
- [如何將本機專案上傳到 GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)
- [GitHub CLI 建立倉庫](https://cli.github.com/manual/gh_repo_create)與[建立發行版](https://cli.github.com/manual/gh_release_create)
- [Git Bundle 格式與用法](https://git-scm.com/docs/git-bundle)
- [MIT 授權](https://opensource.org/license/mit)
