# 提示詞成本與品質核對

想先試多種場景時，下載[離線編輯器](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/latest/download/gta-ps2-shot-studio.html)，勾選「批次製作」，每行寫一個場景。先在本機挑好提示詞，再送出想生成的畫面。編輯器不呼叫模型、不上傳照片，也不會自行生成圖片。

## v2.1.0 與 v2.2.0 的文字量

使用 `o200k_base` 分詞。第一列是兩版入口檔全文，含 YAML 和換行。後三列比較命令列原樣回傳文字與改用 `--output` 存檔後的標準輸出。三筆存檔內容均與舊版逐位元組相同。

| 測量項目 | 舊版 token | 新版 token |
| --- | ---: | ---: |
| SKILL.md 全文 | 1,172 | 407 |
| 雨夜的台北，命令列回傳 | 281 | 2 |
| 夜市範例，命令列回傳 | 441 | 2 |
| 五筆批次，命令列回傳 | 1,998 | 2 |

存檔成功的兩個 token 是 `OK` 和換行。只適用於接收檔案的流程。若模型還要讀入檔案，檔案內容會再次占用上下文。純文字模式維持原輸出。表格未計入對話、工具呼叫、參考照片、推理或圖片生成。它無法預測 App 實際扣點或保證整次用量降到百分之一。

## 重做比較

準備經過檢查的兩份原始碼，在 v2.2.0 根目錄執行。下方路徑假定另一份解壓縮的倉庫位於相鄰目錄。比較工具會執行兩個版本的本機程式。

```sh
python tools/compare.py ../gta-ps2-shot-2.1.0
python tools/compare.py ../gta-ps2-shot-2.1.0 --tokens
```

第一行只用 Python 標準函式庫。第二行需另裝 OpenAI 的 [tiktoken](https://github.com/openai/tiktoken)，首次載入詞表可能需連網。日常使用技能不需要它。

比較工具逐一列舉鏡頭、介面、光線、天氣、訊號和參考照片的 8 × 4 × 7 × 6 × 3 × 5 種組合，輪流套用 25 個場景，再測全部 25 個原版場景。每筆比較完整的提示詞與設定。這測量的是相同結構化輸入的結果。自然語言理解與最終像素仍取決於使用的模型。

## 用檔案交付

```sh
python shot.py "雨夜的台北" --output taipei.txt
python shot.py --example night-market --weather after-rain --overlay map --output night.txt
python shot.py --batch examples/requests.jsonl --output prompts.jsonl
```

既有檔案不會被覆寫。若有無效輸入，整批驗證失敗，不會交出半份資料。一般聊天直接描述場景即可，無須執行指令。
