# 時光便利貼 Today in History

一個用 Python + Streamlit 做的手機桌面小工具。選一個日期，就會即時整理出「這一天發生過什麼事」，分成三個區塊：

| 區塊 | 內容 | 資料來源 |
|---|---|---|
| 世界歷史 | 世界上的重要事件、人物出生或逝世 | Wikipedia「歷史上的今天」 |
| 台灣歷史 | 跟台灣有關的事件、人物 | Wikipedia（由 AI 判斷地區） |
| 今日有點不一樣 | 食物日、生活趣味日 | 網路搜尋（ddgs） |

資料由 Google Gemini（免費方案）整理成簡短的標題和說明。查過的日期會存成快取（`data/cache/`），下次直接顯示。

## 需要準備

- Python 3.11（到 https://www.python.org/downloads/ 下載）
- 一組免費的 Gemini API Key（申請方法見下方第 3 步）

## 安裝與執行

以下指令都在終端機執行（Windows 用「命令提示字元」或 PowerShell，Mac 用「終端機」）。

### 1. 下載專案

在本頁按綠色的「Code」→「Download ZIP」，解壓縮後，在終端機進入資料夾：

```
cd TodayInHistory
```

會用 git 的話也可以：

```
git clone https://github.com/xii13/TodayInHistory.git
cd TodayInHistory
```

### 2. 建立虛擬環境並安裝套件

Windows：

```
py -3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Mac：

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

啟用成功後，終端機前面會出現 `(venv)`。之後每次開新的終端機都要重新執行 `activate` 那一行。

### 3. 設定自己的 Gemini API Key

1. 到 Google AI Studio（https://aistudio.google.com/apikey ）登入 Google 帳號，建立一組免費的 API Key。
2. 把專案裡的 `.env.example` 複製一份，改名為 `.env`。
3. 用記事本打開 `.env`，在 `GEMINI_API_KEY=` 後面貼上你自己的 Key。

注意：`.env` 已列在 `.gitignore`，不會被上傳。**請不要把自己的 Key 分享給別人或貼到網路上。**

### 4. 啟動小工具

```
streamlit run app.py
```

瀏覽器會自動打開 `http://localhost:8501`。要關掉程式，在終端機按 `Ctrl + C`。

## 使用方式

- 打開網頁時會自動查詢今天。
- 選好月份和日期後，按下方的 🔍 圓形按鈕查詢。
- 沒查過的日期需要 20～40 秒整理；查過的日期會直接顯示。
- 每次按 🔍，各區塊會從高分的候選內容中隨機挑一則，所以同一天可能看到不同內容。
- 如果顯示「暫時無法整理」，通常是 Gemini 太忙或搜尋失敗，稍後再試一次就好。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `app.py` | 畫面與整體流程 |
| `wikipedia_api.py` | 抓取 Wikipedia 歷史資料 |
| `fun_search.py` | 搜尋趣味日 |
| `ai_helper.py` | 呼叫 Gemini 整理、驗證與排序 |
| `prompts/` | 給 AI 的提示詞 |
| `style.css` | 手機外框與便利貼樣式 |
| `data/cache/` | 查過的日期快取 |
| `TodayInHistory_PRD.md` | 需求文件 |
| `devlog/` | 開發紀錄 |

## 注意事項

- 內容由 AI 整理，沒有經過人工審核，可能有錯誤，僅供參考。
- 只使用免費服務：Wikipedia API、ddgs 搜尋、Gemini 免費方案。
