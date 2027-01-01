# 發布完整倉庫

一般使用者可直接分享 [完整 ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/latest/download/gta-ps2-shot.zip)。這份指南供維護者使用。

1. 在乾淨的 Git 工作目錄更新外掛版本、安裝說明與版本記錄，確認沒有私人資料或未授權的素材。將預計發布的檔案提交至 Git。
2. 確認 GitHub Actions 的三組測試都通過。下載該次執行的 `gta-ps2-shot-packages` 產物，校驗 `SHA256SUMS`。若要在本機重建，使用下列指令。
3. 對同一個提交建立正式版。上傳 `gta-ps2-shot.zip`、精簡技能 ZIP、外掛 ZIP、單檔編輯器與 `SHA256SUMS`。確認完整包的檔名沒有版本號，讓分享連結保持有效。保留先前的標籤與發行檔。
4. 未登入時從分享連結下載，與發行檔逐位元組比對。解壓後執行 `python tools/full_package.py --verify`，並用頂層 `scripts/build_prompt.py` 產生範例。

## 本機重建

在乾淨的 Linux 環境使用 Git、Python 3.11 以上版本、Node.js 和 sha256sum。

```sh
python -m unittest discover -s tests -v
python tools/studio.py --check
node tests/studio.mjs
python tools/studio.py --standalone
python tools/package.py
python tools/full_package.py
cd dist
sha256sum gta-ps2-shot.zip gta-ps2-shot-studio.html >> SHA256SUMS
sha256sum --check SHA256SUMS
```

完整包依 Git 暫存區逐一讀取所有受追蹤檔案，保留隱藏目錄與權限，不收錄本機的 Git 資料庫或未追蹤檔案。頂層技能檔與外掛內的技能檔共用同一份來源。內部的 `BUNDLE.sha256` 用於發現缺檔或修改，對外發布的 `SHA256SUMS` 用於檢查下載檔。
