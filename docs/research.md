# 提示詞研究與設計取捨

本版檢視英文、繁體中文、簡體中文、韓文、西班牙文與葡萄牙文社群中的公開案例，再以遊戲畫面和圖片生成文件交叉比對。下表收錄 18 個提示詞相關頁面與 3 個對照來源。部分文章刊載同一種做法，數字只代表頁面數。這是目的性取樣，無法代表整個網路或私人模型訓練集。

檢索方向包括「GTA San Andreas PS2 gameplay screenshot prompt」「PS2 photo to game HUD」「GTA 風格照片 指令」「PS2 夜車司機截圖」及不同語言的近義查詢。選取能辨認鏡頭、材質、照片保留條件或遊戲介面配置的範例。排除只有下載入口、無法判讀的內容，以及單純討論遊戲玩法的頁面。未把網路範例的完整提示詞、遊戲原圖或作者程式碼打包進專案。

## 提示詞與案例

| # | 公開資料 | 觀察與本版處理 |
| --- | --- | --- |
| 01 | [聯合新聞網女子漾，日常照轉遊戲畫面](https://woman.udn.com/woman/story/123164/9919795) | 多人、服裝和商店陳設都會影響地點辨識。重繪時逐一記錄人物位置。 |
| 02 | [Zeona Studio，生活梗圖](https://zeona.vercel.app/blog/gta-san-andreas-meme-ai-prompts-2026) | 用一個尚未完成的小動作表達事件。洗衣店範例將手和硬幣停在投幣口旁。 |
| 03 | [Rojaklah，人物與照片轉換](https://rojaklah.com/2026/11/30/use-chatgpt-generate-gta-meme-tkh-301126/) | 將「自己進入遊戲」和「有角色走進照片」分開。預設保留原主體。 |
| 04 | [DC Inside，照片整體重建](https://gall.dcinside.com/mgallery/board/view/?id=zetam&no=1557496&page=1) | 近處人物與遠處陳設要像同一套遊戲畫面，背景也需降低幾何複雜度。 |
| 05 | [FanMang776，GTA 風格梗圖技能](https://github.com/FanMang776/skills/blob/main/creative/gta-style-meme-image-prompt/SKILL.md) | 混搭真人與遊戲角色會刻意製造反差。本專案預設把全景統一成早期 3D 遊戲質感。 |
| 06 | [Reddit，GeminiAI 社群的 PS2 影像討論](https://www.reddit.com/r/GeminiAI/comments/1uhh3pb) | 有人追求類比線材留下的色彩滲出。把這個效果獨立為 composite，預設用乾淨訊號。 |
| 07 | [Baseball Fan Edition，球場情境](https://app.notion.com/p/GTA-San-Andreas-Baseball-Fan-Edition-424a6a1f7db180f8a342c6371071b783) | 球衣和場地是敘事線索。將必留物件與人物身份分開描述。 |
| 08 | [Aadhunik AI，場景照片與風格圖](https://aadhunikai.com/prompts/ps2-era-gta-san-andreas-gameplay-transformation) | 圖一提供構圖，圖二只負責渲染特徵。對應 scene-style。 |
| 09 | [ImgPilot，人物照片](https://imgpilot.app/ai-image-prompts/gta-san-andreas-ps2-character-photo-prompt) | 在簡化臉部時優先保留輪廓、髮型和主要配色。 |
| 10 | [Michael Ly，人物造型與街景](https://milleemd.com/guides/chatgpt-gta-character/) | 人物辨識依賴足夠的畫面占比。增加 portrait 機位，避免全部使用背影。 |
| 11 | [Cindy Zhu，雙圖替換人物](https://cindyzhu.com.au/guides/chatgpt-cj-swap-code.html) | 圖一提供人物，圖二提供環境和姿勢。對應 subject-scene。 |
| 12 | [Uri Cortina，角色連續性](https://recursos.uricortina.com/barrio/) | 在同一組作品中固定人物特徵，只替換地點或動作。 |
| 13 | [PromptCatalog，參數化場景](https://promptcatalog.io/@agwicaksana/gta-san-andreas-ps2-gameplay-screenshot) | 把攝影機位置和介面元素設成獨立選項。 |
| 14 | [Losercore，PS2 自拍與街景](https://losercoreai.com/ps2-filter-prompt) | 霧天與夜景需要不同的遮蔽和局部光源，避免每張都套用橘色夕陽。 |
| 15 | [AI Topic，駕駛近景](https://www.aitopic.com/di-duo-bian-xing-ma-sai-ke-si-ji-jie-tu.html) | 方向盤、車窗與座椅能定位鏡頭。區分駕駛者、乘客與車外視角。 |
| 16 | [鴨梨 AI，夜車司機](https://www.yaliai.com/en/free-image/inspiration/case-9532/) | 與上一例高度重疊，視為同一類技法。保留座艙幾何，移除上下黑邊。 |
| 17 | [ImgPilot，任務完成畫面](https://imgpilot.app/ai-image-prompts/gta-san-andreas-mission-passed-prompt) | 大字會讓畫面讀起來像結算畫面。一般遊玩截圖預設關閉中央標題。 |
| 18 | [HitPaw，五種 GTA 風格方向](https://edimakor.hitpaw.tw/photo-tips/gta-style-photo-prompt.html) | 同一關鍵字也會導向現代宣傳海報。明確排除插畫、電影散景及現代反射。 |

第 06、07 項使用搜尋索引可見的公開段落，其餘引用以實際讀到的頁面內容為準。網站可能移動或更改。

## 對照來源

| # | 資料 | 對照項目 |
| --- | --- | --- |
| 19 | [Push Square，San Andreas 遊玩畫面](https://www.pushsquare.com/news/2021/08/soapbox_gta_san_andreas_is_still_an_open_world_classic) | 參考追車構圖、道路消失點和介面邊距。3:4 直式是本專案的輸出要求。 |
| 20 | [Kotaku，霧與場景尺度](https://kotaku.com/gta-trilogys-san-andreas-now-feels-depressing-without-i-1848047292) | 避免把遠景做成全景地圖。讓背景分層淡去，保留前景行動路線。 |
| 21 | [OpenAI，圖片提示詞指南](https://developers.openai.com/api/docs/guides/image-prompting) | 將畫面、參考圖角色、文字和排除項目拆開，修改時只動指定屬性。 |

## 實測紀錄

| 樣張 | 版本 | 觀察 |
| --- | --- | --- |
| [海岸公路](../examples/short-final.png) · [實際提示詞](../examples/short-final.txt) | 1.0 | 車輛完整入鏡，飛機與進場燈可辨識。保留原始提示詞供回看，含額外的尺寸請求。 |
| [雨後夜市](../examples/night-market.png) · [實際提示詞](../examples/night-market.txt) | 2.0 | 夜色保留，路面有局部反光。左下角只有一個小地圖。無法由單張圖證明地圖道路完全吻合。 |
| [自助洗衣店](../examples/wash-cycle.png) · [實際提示詞](../examples/wash-cycle.txt) | 2.0 | 人物、投幣口、硬幣與貓都可辨識。背景機器有多邊形輪廓，沒有疊加介面。 |

三張原始輸出均為 1086 × 1448。這些結果用於示範構圖和檢查畫面，不是統計品質指標。沒有對不同模型做排名，沒有把「100 倍」當作品質測量結果。文字測試只驗證組合規則，無法保證每次重繪的人物相似度、招牌拼字或介面精度。
