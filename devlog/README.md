# 開發紀錄索引

一天一個紀錄檔，撰寫格式請依照 [TEMPLATE.md](TEMPLATE.md)。

| 日期 | 任務編號 | 當日重點 | 主要異動檔案 |
|---|---|---|---|
| [2026-12-08](2026-12-08.md) | #01～#02 | 建立開發紀錄制度、還原台灣蒐集器、CLAUDE.md 開發規則 | devlog/、CLAUDE.md、collect_taiwan.py |
| [2026-12-09](2026-12-09.md) | #03～#59 | 清除程式碼重新開始、git 初始化、手機桌面小工具介面（日期選單、手機外框、便利貼樣式）、開發紀錄改為每日一檔、Wikipedia 蒐集器（取得資料、原始層資料格式、存檔）、Gemini 串接規劃與連線測試、AI Prompt 與首次測試、AI 輸出驗證與合併、批次處理 165 筆與 Prompt 調整、SQLite 資料庫模組、審核工具與首次審核、小工具顯示真實資料、趣味日查證與資料檔、趣味日接上審核與顯示、蒐集 12 月整月資料、AI 整理 12 月（進行中）、測試 Gemini 搜尋連網、趣味日來源討論、ddgs 套件掃描、架構改為即時抓取並清除舊資料、PRD v2.0、刪除舊程式、即時取得 Wikipedia 資料並顯示、新版歷史提示詞、API Key 使用規則、改用 Gemini 3.5 Flash-Lite、AI 一次整理一天、小工具顯示 AI 結果、JSON 快取、趣味日搜尋與 AI 整理、錯誤處理與 AI 標示、整理套件清單、查詢按鈕與備用模型 | app.py、style.css、wikipedia_api.py、fun_search.py、collect_wikipedia.py、collect_fun_days.py、ai_helper.py、database.py、review.py、prompts/、data/raw/、data/processed/、devlog/ |
| [2026-12-10](2026-12-10.md) | #60～#67 | 歷史提示詞加上標題忠於原文規定、相關條目名稱交給 AI 命名、Wikipedia 改台灣繁體、趣味日搜尋調整與「今日不有趣」、趣味日提示詞調整、隨機顯示前 3 名、人物標題補出生逝世、檢查並修正 12/10 快取、說明字數放寬為 30 字 | prompts/history_prompt.txt、wikipedia_api.py、fun_search.py、app.py、TodayInHistory_PRD.md、data/cache/、devlog/、prompts/fun_prompt.txt、ai_helper.py |
| [2026-12-11](2026-12-11.md) | #68～#69 | 測試趣味日搜尋改用 duckduckgo，實測較不穩定，維持 yahoo；新增 README 與 .env.example 供同學下載使用 | devlog/、README.md、.env.example |
