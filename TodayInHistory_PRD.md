# 時光便利貼 Today in History
## 專案需求規格書（PRD）與開發執行手冊

- 文件版本：1.0
- 整理日期：2026-12-07
- 專案型態：Python 小型專題／可展示的 MVP
- 預計開發期程：5 天
- 開發環境：macOS、VS Code、Python、虛擬環境（venv）

---

# 1. 專案概述

## 1.1 專案名稱

**時光便利貼 Today in History**

## 1.2 專案發想

每天都有值得記住的歷史事件、人物故事、文化作品與生活趣聞，但一般人不一定會主動搜尋，也很難每天接觸到不同領域的知識。

本專案希望把「歷史上的今天」做成一個輕鬆、可探索、具有生活感的每日內容工具。使用者選擇月份與日期後，就能看到當天值得認識的世界歷史、台灣歷史，以及有趣的節日或文化紀念日。

## 1.3 專案定位

本專案採用**歷史探索型**方向，不只收錄戰爭、政治或重大災難，也希望呈現能幫助使用者理解世界、文化與生活如何形成的事件。

內容選擇的核心問題：

> 這件事是否值得使用者花一點時間認識？它是否有知識價值、故事性、文化意義，或能幫助理解世界的某個面向？

## 1.4 專案目標

1. 建立可依月份、日期查詢的每日內容介面。
2. 提供世界歷史、台灣歷史與趣味內容三種內容區塊。
3. 建立可重複使用的資料蒐集、整理、篩選與審核流程。
4. 使用 AI 協助翻譯、摘要、分類與結構化，而不是讓 AI 任意創造歷史事實。
5. 保留資料來源、來源網址、日期完整度及人工審核狀態。
6. 在五天開發期內完成可操作、可展示的 MVP。

## 1.5 MVP 範圍與限制

- 系統以全年 365 天為日期查詢範圍，閏年 2 月 29 日另外處理。
- 每天規劃三個主要內容區塊：世界歷史、台灣歷史、今日有點不一樣。
- 不承諾五天內完成並人工查證 1,095 筆正式資料。MVP 可先完成全年日期查詢功能，再逐步填入通過審核的內容。
- 日期只有年份、沒有確切月日的資料可以保留為候選資料，但不得出現在每日正式展示頁面。
- AI 的推薦收錄結果不等於人工核准。

---

# 2. 目標使用者與使用情境

## 2.1 目標使用者

希望透過簡短、有趣的內容認識歷史、台灣文化、人物、科技、娛樂或生活知識的一般使用者。

## 2.2 主要使用情境

1. 使用者開啟網站。
2. 使用者透過月份與日期下拉選單選擇日期。
3. 系統讀取該日期已核准的資料。
4. 畫面顯示三張主要內容卡片：
   - 世界歷史
   - 台灣歷史
   - 今日有點不一樣
5. 使用者閱讀標題、摘要、事件年份與來源資訊。

## 2.3 操作原則

- 不使用完整月曆元件，先採用月份與日期下拉選單。
- 不要求使用者選擇年份；查詢重點是「某月某日的歷史」。
- 介面在電腦瀏覽器中呈現手機比例的版面，方便專題展示；不開發原生 iOS／Android App。

---

# 3. 內容規劃與分類

## 3.1 三大展示區塊

### A. 世界歷史

收錄世界各地具有知識價值、故事性、文化意義或歷史影響的事件。可涵蓋政治、科技、人物、文化、運動、商業等不同領域。

### B. 台灣歷史

收錄台灣歷史、社會發展、文化資產、人物、重要制度或具有地方文化意義的事件。

### C. 今日有點不一樣

與嚴格意義的歷史事件分開，呈現比較輕鬆的趣味內容，例如：

- 國際趣味節日或紀念日
- 角色生日（例如布丁狗等角色）
- 動畫、漫畫、遊戲的重要紀念日
- 有可靠來源的冷知識或生活趣聞

趣味內容應保留來源與審核狀態，不因為內容輕鬆就降低查證要求。

## 3.2 八種正式歷史事件類型

世界歷史與台灣歷史皆可使用以下分類：

| ID | 中文名稱 | 收錄方向 |
|---|---|---|
| `politics_society` | 政治與社會 | 政治運動、社會變遷、制度轉折、重要社會事件 |
| `science_technology` | 科學與科技 | 科學發現、技術突破、重要發明與科技發展 |
| `people` | 人物 | 具歷史或文化代表性人物的出生、逝世、成就或人生轉折 |
| `culture_entertainment` | 文化與娛樂 | 電影、動畫、漫畫、遊戲、音樂、文學等代表性作品或事件 |
| `sports` | 運動 | 重要賽事、紀錄、運動發展與具代表性的體育事件 |
| `business_brand` | 商業與品牌 | 重要企業創立、品牌形成、具代表性的產品或商業發展 |
| `disasters_special` | 災難與特殊事件 | 具重要歷史意義的災難、特殊事件或重大轉折 |
| `curious_history` | 冷門歷史與趣味知識 | 有可靠史料支持、值得探索的冷門歷史與特殊知識 |

## 3.3 已確認可納入的題材

- 具代表性人物的出生與逝世。
- 代表性文化作品的起源或重要發表事件，例如漫畫首次連載、電影首映、遊戲正式發售。
- 重要企業創立、品牌建立或具歷史意義的產品。
- 政策、法律或制度若確實構成重大歷史轉折，可以納入；不是所有法規修正都值得收錄。

## 3.4 排除原則

一般情況下不收錄：

- 一般行政公告。
- 例行性法規修正或行政作業。
- 普通政府工作或例行會議。
- 影響有限的人事異動。
- 一般商品上市、促銷或普通產品更新。
- 沒有可靠證據的傳聞。
- 只有日期、缺乏事件內容的資料。
- 無法確認事件日期的資料，不得直接進入每日正式展示。

注意：以上是編輯原則，不是機械式封鎖。若原本看似普通的政策或制度，經可靠資料證實具有重大歷史影響，仍可送人工複核。

---

# 4. 內容評分與審核制度

## 4.1 五項評分標準

每項 0–2 分，總分 0–10 分。

| 評分項目 | 0 分 | 1 分 | 2 分 |
|---|---|---|---|
| 歷史重要性 | 影響很小或不明 | 有一定影響 | 具有明顯歷史影響或代表性 |
| 知識價值 | 幾乎沒有新知 | 能補充部分背景 | 能幫助理解歷史、文化或世界 |
| 故事性 | 缺乏具體內容 | 有部分故事脈絡 | 有清楚、有吸引力的故事 |
| 獨特性 | 普通、常見 | 有一些特色 | 特別、少見或容易引起好奇 |
| 文化／大眾關聯性 | 與大眾關聯低 | 對部分族群有意義 | 具有廣泛或重要文化關聯 |

## 4.2 分數與 AI 推薦結果

| 總分 | `recommendation` | 處理方式 |
|---|---|---|
| 7–10 | `include` | 建議收錄，仍須人工確認 |
| 5–6 | `manual_review` | 交由人工判斷 |
| 0–4 | `exclude` | 通常排除 |

評分是專案內部的內容編輯工具，不代表客觀、普遍適用的歷史重要性排名。

## 4.3 必要的人工審核狀態

`recommendation` 與 `review_status` 必須分開：

- `recommendation`：AI 對內容價值的建議。
- `review_status`：資料目前的人工處理狀態。

建議狀態：

| `review_status` | 意義 |
|---|---|
| `pending_review` | 等待人工審核 |
| `pending_date_review` | 日期仍待確認 |
| `approved` | 人工確認通過，可正式展示 |
| `rejected` | 人工確認不收錄 |

AI 不得自行把資料標記為 `approved`。只有人工查核後才可以核准。

## 4.4 日期規則

1. 事件日期必須有可靠來源支持。
2. 只有年份，例如「1969 年首次連載」，不得自行推測月份與日期。
3. 不可把資料發布日、登錄日、公告日誤當成歷史事件發生日。
4. 日期不完整時可保留候選資料，但不得進入每日正式展示。
5. 不得為了填滿每日內容而猜測日期。
6. 日期必須檢查月份與日期範圍，並注意閏年 2 月 29 日。
7. 如果來源記載的是某段期間而非單一日期，應保留原始描述並交由人工判斷，不可擅自轉成單日事件。

---

# 5. 資料來源與蒐集策略

## 5.1 世界歷史：Wikipedia On This Day

使用 Wikimedia REST API 的 On This Day 端點，分別蒐集英文與中文資料：

```text
https://en.wikipedia.org/api/rest_v1/feed/onthisday/all/MM/DD
https://zh.wikipedia.org/api/rest_v1/feed/onthisday/all/MM/DD
```

其中 `MM` 為兩位數月份，`DD` 為兩位數日期。

主要資料類型：

- `events`
- `births`
- `deaths`

目前程式已完成中英文資料蒐集與 JSON 輸出測試。資料端點可能有實驗性或服務變動風險，因此程式需保留錯誤處理，並把 Wikipedia 當作候選資料來源，而非最終唯一史料。

### 已完成的輸出檔案範例

```text
data/raw/
├── wikipedia_12_06_en.json
├── wikipedia_12_06_zh.json
└── wikipedia_12_06_all.json
```

檔名日期是測試日期示例；正式程式可改成依查詢日期自動命名。

## 5.2 台灣歷史：文化部文化資產局「文資局史蹟」

官方資料集頁面：

- https://data.gov.tw/dataset/114131

JSON 端點：

- https://data.boch.gov.tw/opendata/v2/assetsCase/3.2.json

資料可能包含：

- `caseName`
- `briefDescribe`
- `registerReason`
- `caseUrl`
- `announcementList`

**重要限制：** `announcementList.registerDate` 是史蹟登錄日期，不等於史蹟所代表的歷史事件發生日。不能直接拿來當作「歷史上的今天」日期。

目前台灣歷史蒐集程式設計為：
- 下載史蹟 JSON。
- 取出名稱與描述。
- 從文字中找出可能的日期。
- 將日期放在 `date_candidates`。
- 正式日期欄位先留空。
- 標記為 `pending_date_review`。
- 輸出 `data/raw/taiwan_history.json`。

程式找到的日期可能是公告日期、登錄日期或其他背景日期，因此一定要人工確認。

## 5.3 國家文化記憶庫

可作為台灣歷史、人物、文化與地方故事的補充來源。

- 入口網站：https://memory.culture.tw/
- 開放資料與 API 使用方式、授權及申請條件應以官方最新說明為準。
- 部分開放資料可下載；OpenAPI 可能需要申請 API Key，且可能有固定 IP 等條件。
- 使用前須確認資料集授權、欄位定義與日期欄位意義。

## 5.4 國家記憶圖書館故事資料集

可作為故事與地方記憶補充資料：

- 資料集頁面：https://data.gov.tw/dataset/24967

可能包含 `dates`、`name`、`content`、`places`、`timelines` 等欄位。`dates` 不一定代表單一事件發生日，必須讀取資料集說明並人工確認。

## 5.5 趣味日與角色紀念日

趣味日資料建議先採用小型人工整理 JSON，不要一開始就依賴大量不穩定的網路爬蟲。

候選題材：
- 國際趣味節日。
- 官方公布的角色生日。
- 動畫、漫畫、遊戲的重要發表或紀念日。
- 有可靠來源的趣味知識。

例如角色生日，應先確認官方品牌或官方角色介紹頁面。未找到可靠官方來源時，保持 `pending_review`，不可當作已證實資料。

---

# 6. 系統架構與資料流程

## 6.1 技術選擇

| 技術 | 用途 |
|---|---|
| Python | 專案主要程式語言 |
| VS Code | 程式編輯與執行 |
| `venv` | 專案獨立的 Python 虛擬環境 |
| `requests` | 呼叫公開 API、取得資料 |
| `pandas` | 資料整理、清理與分析（需要時使用） |
| `google-genai` | 呼叫 Gemini API |
| `python-dotenv` | 從 `.env` 讀取 API Key |
| SQLite | 儲存整理完成的正式資料 |
| Streamlit | 建立互動式網頁介面 |
| CSS | 調整介面風格 |
| JSON | 暫存原始資料與趣味日種子資料 |

## 6.2 系統資料流程

```text
公開資料來源／API
        ↓
Python 蒐集原始候選資料
        ↓
原始 JSON 暫存（data/raw）
        ↓
整理欄位、清理文字、初步去重
        ↓
送入 Gemini API
        ↓
翻譯、摘要、標題、分類、評分、JSON 結構化
        ↓
Python 驗證輸出
        ↓
檢查日期、來源、欄位、重複資料
        ↓
人工審核
        ↓
通過者存入 SQLite
        ↓
Streamlit 依月份／日期查詢
        ↓
顯示三大內容卡片
```

## 6.3 AI 的工作範圍

Gemini API 的主要工作：
- 將英文內容翻譯成繁體中文。
- 把長篇描述整理成適合閱讀的摘要。
- 產生清楚且有吸引力的標題。
- 從八種事件類型中分類。
- 依照評分標準提供收錄建議。
- 按照指定 JSON 格式輸出。

Gemini 不應被當成自動查證系統。Python 先取得來源資料，再把來源文字交給 Gemini 整理。除非另外整合搜尋或 grounding 工具，否則不能宣稱 Gemini 已自行上網搜尋或確認所有事實。

## 6.4 資料分層

- `data/raw/`：原始 API 回應或尚未整理的候選資料。
- `data/history.db`：通過人工審核、準備正式展示的資料。
- `.env`：API Key 等機密設定。
- `images/`：介面使用的圖片與插圖。
- `prompts/`：AI 提示詞。

SQLite 對本專案足夠。即使最終有 365 天、每天三個內容區塊，資料量仍很小，沒有必要一開始就使用大型資料庫。

---

# 7. 專案資料夾結構

建議結構：

```text
TodayInHistory/
├── app.py
├── database.py
├── collect_wikipedia.py
├── collect_taiwan.py
├── collect_fun_days.py
├── ai_helper.py
├── prompts/
│   └── history_filter_prompt.txt
├── data/
│   ├── history.db
│   └── raw/
│       ├── wikipedia_12_06_en.json
│       ├── wikipedia_12_06_zh.json
│       ├── wikipedia_12_06_all.json
│       └── taiwan_history.json
├── images/
├── style.css
├── requirements.txt
├── .env
├── .gitignore
└── venv/
```

各檔案用途：

| 檔案 | 用途 |
|---|---|
| `app.py` | Streamlit 主程式與頁面 |
| `database.py` | 建立 SQLite、寫入與查詢資料 |
| `collect_wikipedia.py` | 蒐集英文與中文 Wikipedia On This Day |
| `collect_taiwan.py` | 蒐集台灣文化資產相關候選資料 |
| `collect_fun_days.py` | 蒐集或讀取趣味日資料 |
| `ai_helper.py` | Gemini API 呼叫、Prompt 載入與輸出驗證 |
| `prompts/history_filter_prompt.txt` | 歷史資料篩選 Prompt |
| `data/raw/` | 原始候選資料 |
| `data/history.db` | 正式資料庫 |
| `style.css` | 介面樣式 |
| `.env` | API Key |
| `.gitignore` | 排除虛擬環境、API Key、暫存檔等 |

---

# 8. 開發環境設定（Day 1）

使用 macOS 與 VS Code。

## 8.1 確認 Python

在 VS Code 終端機輸入：

```bash
python3 --version
```

若已安裝，會顯示 Python 版本。

## 8.2 建立專案資料夾並進入

```bash
mkdir TodayInHistory
cd TodayInHistory
```

若資料夾已經建立，直接在 VS Code 開啟該資料夾即可。

## 8.3 建立虛擬環境

```bash
python3 -m venv venv
```

虛擬環境應放在專案資料夾內，不要放進 Python 安裝目錄。

## 8.4 啟用虛擬環境

```bash
source venv/bin/activate
```

成功後，終端機提示符通常會出現 `(venv)`。

## 8.5 安裝套件

```bash
pip install requests pandas google-genai python-dotenv streamlit
```

## 8.6 VS Code 選擇 Python Interpreter

選擇專案中的：

```text
./venv/bin/python
```

## 8.7 建立資料夾與檔案

依照第 7 節建立專案結構。

## 8.8 建立 `requirements.txt`

```bash
pip freeze > requirements.txt
```

## 8.9 建立 `.gitignore`

至少排除：

```gitignore
venv/
.env
__pycache__/
*.pyc
.DS_Store
```

## 8.10 測試 Streamlit 專案

確認 `app.py` 可執行。使用：

```bash
streamlit run app.py
```

或依照當時測試程式的內容執行。確認終端機沒有錯誤，瀏覽器能開啟頁面。

### 已知完成狀態

使用者已確認：
- Python 已安裝。
- VS Code 已安裝。
- `venv` 已建立並成功啟用。
- 五個套件已安裝。
- 專案資料夾與 Python 檔案已建立。
- `.gitignore` 與 `requirements.txt` 已完成。
- VS Code 已選擇 `venv/bin/python`。
- `app.py` 測試成功。

因此 Day 1 環境設定已完成。

---

# 9. Day 2：資料蒐集

## 9.1 世界歷史資料蒐集

已完成雙語 Wikipedia On This Day 蒐集器測試。

資料處理概念：
1. 輸入月份與日期。
2. 分別呼叫英文與中文 API。
3. 讀取 `events`、`births`、`deaths`。
4. 將資料轉成統一欄位。
5. 加上語言、來源與待審核狀態。
6. 移除完全重複的資料。
7. 輸出英文、中文與合併 JSON。

統一資料欄位示例：

```json
{
  "month": 12,
  "day": 6,
  "event_year": 1979,
  "category": "world_history",
  "event_type": "politics_society",
  "language": "en",
  "title": "Example event",
  "description": "Original event description",
  "source_name": "Wikipedia On This Day",
  "source_url": "https://en.wikipedia.org/",
  "review_status": "pending_review"
}
```

以上為欄位格式示意，非真實事件資料。

注意：
- 英文與中文可能是同一事件的不同語言版本，文字不同不代表事件不同。
- 第一階段只刪除完全相同資料；語意去重可在 AI 或人工審核階段處理。
- Wikipedia 適合當候選入口，重要事件仍應查找更可靠或更直接的來源。

## 9.2 台灣歷史資料蒐集

目前已準備 `collect_taiwan.py`，使用文化部文化資產局公開 JSON。

程式目標：
1. 連線官方 JSON。
2. 檢查 HTTP 回應與 JSON 格式。
3. 讀取史蹟名稱與描述。
4. 從描述文字找出日期候選。
5. 將候選日期與原始文字保留。
6. 不把候選日期直接當成正式事件日期。
7. 輸出 `data/raw/taiwan_history.json`。

### 日期辨識規則

程式嘗試辨識：
- `民國68年12月10日`
- `68年12月10日`（若來源文字沒有民國字樣，需特別小心判讀，不能一律假設是民國年）
- `1979年12月10日`
- `1979-12-10`
- `1979/12/10`

民國年換算西元年：

```text
西元年 = 民國年 + 1911
```

### 目前程式版本

以下是先前討論提供的初版，可作為檢查與測試基礎。若程式已經修改，請以專案中的實際版本為準。

```python
import requests
import json
import re
from pathlib import Path

DATA_URL = (
    "https://data.boch.gov.tw/opendata/v2/assetsCase/3.2.json"
)


def extract_date_candidates(text):
    if not text:
        return []

    candidates = []

    pattern_chinese = (
        r"(民國)?\s*(\d{2,4})年\s*"
        r"(\d{1,2})月\s*(\d{1,2})日"
    )

    for match in re.finditer(pattern_chinese, text):
        roc = bool(match.group(1))
        year = int(match.group(2))
        month = int(match.group(3))
        day = int(match.group(4))

        if roc:
            year += 1911

        if not (1 <= month <= 12 and 1 <= day <= 31):
            continue

        candidates.append({
            "year": year,
            "month": month,
            "day": day,
            "original_text": match.group(0)
        })

    pattern_numeric = (
        r"(?<!\d)(\d{4})[-/](\d{1,2})[-/](\d{1,2})(?!\d)"
    )

    for match in re.finditer(pattern_numeric, text):
        year = int(match.group(1))
        month = int(match.group(2))
        day = int(match.group(3))

        if not (1 <= month <= 12 and 1 <= day <= 31):
            continue

        candidates.append({
            "year": year,
            "month": month,
            "day": day,
            "original_text": match.group(0)
        })

    unique = []
    seen = set()

    for item in candidates:
        key = (item["year"], item["month"], item["day"])
        if key not in seen:
            seen.add(key)
            unique.append(item)

    return unique


def collect_taiwan_history():
    headers = {
        "User-Agent": "TodayInHistory/1.0 (student project)"
    }

    try:
        print("正在連接文化部文化資產局...")
        response = requests.get(
            DATA_URL,
            headers=headers,
            timeout=60
        )
        response.raise_for_status()
        data = response.json()

    except requests.RequestException as error:
        print(f"資料蒐集失敗：{error}")
        return []

    except ValueError as error:
        print(f"JSON 格式讀取失敗：{error}")
        return []

    if not isinstance(data, list):
        print("資料格式與預期不同，請檢查 API。")
        return []

    records = []

    for item in data:
        title = item.get("caseName", "")

        description = (
            item.get("briefDescribe", "")
            or item.get("registerReason", "")
            or item.get("content", "")
        )

        if not title or not description:
            continue

        date_text = " ".join([
            str(item.get("briefDescribe", "")),
            str(item.get("registerReason", "")),
            str(item.get("content", ""))
        ])

        date_candidates = extract_date_candidates(date_text)

        record = {
            "month": None,
            "day": None,
            "event_year": None,
            "category": "taiwan_history",
            "event_type": "historic_site",
            "title": title,
            "description": description,
            "source_name": "文化部文化資產局－文資局史蹟",
            "source_url": item.get("caseUrl", ""),
            "date_candidates": date_candidates,
            "review_status": "pending_date_review"
        }

        records.append(record)

    return records


def save_taiwan_data(records):
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "taiwan_history.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            records,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"\n資料已儲存：{output_path}")


if __name__ == "__main__":
    records = collect_taiwan_history()

    print("\n========== 台灣史蹟蒐集結果 ==========")
    print(f"成功取得：{len(records)} 筆資料")

    for record in records[:5]:
        print("\n------------------------------")
        print("名稱：", record["title"])
        print("描述：", record["description"][:150])
        print("候選日期：", record["date_candidates"])
        print("來源：", record["source_url"])

    if records:
        save_taiwan_data(records)
```

### 執行方式

在 VS Code 終端機，確認位於專案根目錄且 `venv` 已啟用：

```bash
python collect_taiwan.py
```

測試時檢查：
- 是否成功連線。
- 取得筆數是否大於 0。
- 是否建立 `data/raw/taiwan_history.json`。
- 前幾筆名稱與描述是否合理。
- 日期候選是否可能是登錄日、公告日或其他日期。
- `source_url` 是否有值。

**目前進度註記：** 台灣歷史蒐集程式已規劃並提供，但是否已在使用者電腦成功執行，需以實際測試結果確認；不可僅因程式已寫好就視為測試成功。

## 9.3 趣味日資料蒐集

建議先建立一份人工整理的 JSON，讓 MVP 有可展示的內容。

例如：

```json
[
  {
    "month": 1,
    "day": 1,
    "title": "趣味日示例",
    "description": "這裡放經查證後的簡短介紹。",
    "event_type": "fun_day",
    "source_name": "官方來源名稱",
    "source_url": "https://example.com/",
    "review_status": "pending_review"
  }
]
```

注意：上方是格式示意，不代表該日期確實有此節日。正式內容必須逐筆確認來源。

---

# 10. 歷史資料篩選 Prompt（AI 提示詞）

## 10.1 Prompt 的目的

Prompt 放在：

```text
prompts/history_filter_prompt.txt
```

用來規範 Gemini 如何處理 Python 提供的候選歷史資料。目標是讓輸出格式一致、分類一致、評分標準一致，並降低日期與史實被 AI 自行補寫的風險。

Prompt 本身不負責搜尋資料；資料由 Python 蒐集後再交給 AI。

## 10.2 可直接使用的 Prompt 範本（v1.0）

請將以下內容作為 `prompts/history_filter_prompt.txt` 的基礎版本。若現有檔案已有額外修訂，請保留並合併，不必覆蓋掉更完整的規則。

```text
你是「時光便利貼 Today in History」專案的歷史資料編輯助理。

【一、專案介紹】
本專案是一個每日歷史探索工具。使用者選擇月份與日期後，可以閱讀世界歷史、台灣歷史，以及趣味紀念日等內容。

本專案採取「歷史探索型」內容方向，不只收錄傳統重大政治或戰爭事件，也收錄具有知識價值、故事性、獨特性、文化意義或大眾關聯性的事件。

你的工作是根據使用者提供的原始資料：
1. 整理及翻譯內容。
2. 撰寫清楚、準確、適合一般使用者閱讀的標題與摘要。
3. 判斷事件分類。
4. 依照指定標準評分。
5. 提出收錄建議。
6. 按照指定 JSON 格式輸出。

你不是搜尋引擎，也不能假裝已經查證未提供的資料。只能根據輸入內容與來源資訊判斷。

【二、事件分類】
event_type 必須使用以下其中一個 ID：

1. politics_society
   政治、社會運動、制度變遷、重大社會事件。

2. science_technology
   科學發現、重要發明、科技突破與技術發展。

3. people
   具歷史或文化代表性人物的出生、逝世、成就或人生轉折。

4. culture_entertainment
   具代表性的電影、動畫、漫畫、遊戲、音樂、文學及文化作品事件。

5. sports
   重要體育賽事、紀錄、運動發展與代表性運動事件。

6. business_brand
   重要企業創立、品牌建立、具歷史意義的產品或商業發展。

7. disasters_special
   具有歷史意義的災難、特殊事件或重大轉折。

8. curious_history
   有可靠史料支持、值得探索的冷門歷史與特殊知識。

若資料不足以判斷分類，請在 review_notes 說明，不可自行創造分類 ID。

【三、收錄範圍】
可以考慮收錄：
- 具代表性人物的出生、逝世或重要成就。
- 代表性文化作品的首次連載、首映、正式發表或重要里程碑。
- 重要企業創立、品牌建立或具歷史意義的商業事件。
- 科技、科學、體育、政治、社會與文化的重要發展。
- 有可靠來源支持的冷門歷史與趣味知識。
- 確實造成重大歷史影響的政策、法律或制度轉折。

通常不收錄：
- 一般行政公告。
- 例行性法規修正或行政作業。
- 普通政府工作或例行會議。
- 影響有限的人事異動。
- 一般商品上市、促銷或普通產品更新。
- 沒有可靠證據的傳聞。
- 只有日期而沒有足夠事件內容的紀錄。

注意：不能只因事件屬於政策或法律就自動排除；若有證據顯示它是重大歷史轉折，仍可建議人工審核。

【四、五項評分標準】
每項 0 至 2 分，總分 0 至 10 分。

1. historical_significance（歷史重要性）
0：影響很小或不明。
1：有一定影響。
2：具有明顯歷史影響或代表性。

2. knowledge_value（知識價值）
0：幾乎沒有新知。
1：能補充部分背景。
2：能幫助理解歷史、文化或世界。

3. story_value（故事性）
0：缺乏具體內容。
1：有部分故事脈絡。
2：有清楚且值得閱讀的故事。

4. uniqueness（獨特性）
0：普通、常見。
1：有一些特色。
2：特別、少見或容易引起好奇。

5. public_relevance（文化／大眾關聯性）
0：與大眾關聯低。
1：對部分族群有意義。
2：具有廣泛或重要文化關聯。

總分與 recommendation：
- 7–10 分：include
- 5–6 分：manual_review
- 0–4 分：exclude

評分是本專案的編輯參考，不是客觀歷史排名。

【五、日期規則】
1. 日期必須根據輸入資料中的可靠來源判斷。
2. 不得自行推測、補完或創造事件日期。
3. 只有年份而沒有月份與日期時，event_year 可以保留，month 與 day 必須為 null。
4. 不得把資料發布日期、公告日期、登錄日期或網頁更新日期直接當作事件發生日。
5. 若無法判斷輸入日期究竟是事件日期還是登錄／公告日期，請在 review_notes 說明。
6. 若日期資訊不足，應保留為候選資料，不得標記為 approved。
7. date_type 使用下列值：
   - event：來源明確指向事件發生日
   - publication：資料或作品的出版／發表日期
   - registration：登錄或登記日期
   - announcement：公告日期
   - unknown：無法判斷
8. 若事件本身是作品首次連載、電影首映、遊戲發售等，publication 類日期可能正是該作品事件的日期；但必須確認來源描述與事件定義一致。

【六、來源規則】
1. 優先保留輸入資料提供的 source_name 與 source_url。
2. 不得捏造來源名稱、網址、引文或查證結果。
3. 若沒有來源網址，source_url 留空字串，並在 review_notes 說明來源不足。
4. 若來源只能支持年份，不能把日期補成月日。
5. 來源可靠性與日期完整度是必要審核條件，不能只靠高分通過。

【七、文字整理規則】
1. 使用繁體中文。
2. 標題簡潔、清楚、有吸引力，但不可誇大。
3. description 以一般讀者容易理解為原則，保留事件核心事實。
4. 不得加入輸入資料沒有支持的細節。
5. 不確定的資訊應明確標示，不可寫成確定事實。
6. 不要輸出 Markdown、說明文字或程式碼圍欄，只輸出合法 JSON。

【八、輸出格式】
請輸出單一 JSON 物件，欄位如下：

{
  "title": "",
  "description": "",
  "region": "taiwan or world",
  "event_type": "",
  "event_year": null,
  "month": null,
  "day": null,
  "date_type": "unknown",
  "historical_significance": "",
  "discovery_value": "",
  "scores": {
    "historical_significance": 0,
    "knowledge_value": 0,
    "story_value": 0,
    "uniqueness": 0,
    "public_relevance": 0
  },
  "total_score": 0,
  "recommendation": "manual_review",
  "review_status": "pending_review",
  "source_name": "",
  "source_url": "",
  "review_notes": ""
}

【九、重要限制】
1. recommendation 與 review_status 是不同欄位，不可混為一談。
2. recommendation 只能是 include、manual_review、exclude 其中之一。
3. review_status 預設為 pending_review；若日期不完整或日期性質不明，可使用 pending_date_review。
4. AI 不得自行將 review_status 設為 approved。
5. 只有人工完成來源、事實與日期確認後，才可標記 approved。
6. 不可因為分數高就忽略來源不足或日期不完整。
7. 收錄價值與日期完整度必須分開判斷。
8. 即使 recommendation 為 include，若缺少確切月份或日期，仍不得標記為 approved。
9. 不得為了符合每日展示需求而推測事件日期。
10. 日期不完整的資料可以保留為候選資料，但不得進入每日便利貼正式展示。
```

## 10.3 Prompt 測試案例與預期結果

### 案例 A：美麗島事件

- 事件：美麗島事件。
- 日期：1979 年 12 月 10 日。
- 預期：有重要歷史意義，可得到較高分數。
- recommendation：可為 `include`。
- review_status：仍為 `pending_review`，等待人工核對來源與日期。

### 案例 B：一般行政命令修正

- 事件：只有一般行政修正描述，沒有證據顯示造成重大制度或歷史影響。
- 預期：分數偏低。
- recommendation：通常為 `exclude`。
- 注意：若補充證據顯示它其實是重大制度轉折，應重新評估。

### 案例 C：哆啦A夢漫畫首次連載

- 事件：作品於 1969 年開始連載。
- 預期：文化代表性可能很高，可建議 `include`。
- 但若可靠來源只提供 1969 年，沒有確切月日：
  - `event_year` 可填 1969。
  - `month` 必須為 null。
  - `day` 必須為 null。
  - 不得進入每日正式展示。
  - `review_status` 應保持待審核或日期待確認。

以上案例用來測試規則，不代表任何 AI 分數都必須固定相同；重點是日期與來源限制不可違反。

---

# 11. Day 3：Gemini API 整合

## 11.1 選擇 Gemini 的原因

專案採用免費額度的雲端 AI API，優先測試 Gemini；若額度、模型可用性或服務條件不合適，再考慮 OpenRouter 的免費模型。

實際可用模型、免費額度、速率限制與使用條款可能變動，實作時需查看官方最新文件，不應把免費額度視為永久保證。

## 11.2 安裝與設定

已在 Day 1 安裝 `google-genai` 與 `python-dotenv`。

在專案根目錄建立 `.env`：

```env
GEMINI_API_KEY=在此放入自己的API金鑰
```

不要把真實 API Key 寫進 Python 程式碼，也不要上傳到 GitHub。

`.gitignore` 必須包含：

```gitignore
.env
venv/
```

## 11.3 建議 `ai_helper.py` 工作內容

1. 使用 `python-dotenv` 讀取 API Key。
2. 使用官方 `google-genai` SDK 建立 Gemini Client。
3. 讀取 `prompts/history_filter_prompt.txt`。
4. 把單筆或批次候選資料與 Prompt 組合。
5. 呼叫 Gemini。
6. 解析 JSON。
7. 驗證必要欄位、資料型態、分類 ID、分數範圍與 recommendation。
8. 若模型輸出無法解析，記錄錯誤，不可直接寫入正式資料庫。
9. 保留原始輸入與 AI 輸出，方便追查。

## 11.4 Python 端必要驗證

至少驗證：
- `title`、`description` 是否為字串。
- `region` 是否為 `taiwan` 或 `world`。
- `event_type` 是否屬於八種正式 ID。
- `event_year`、`month`、`day` 是否為整數或 null。
- 月份是否為 1–12。
- 日期是否符合該月份與閏年規則。
- 五項分數是否各為 0、1、2。
- `total_score` 是否等於五項分數加總。
- `recommendation` 是否為允許值。
- `review_status` 是否為允許值。
- `source_url` 是否存在且格式合理。
- 若 month 或 day 為 null，不可核准為正式展示。
- AI 不可把資料設成 `approved`。

## 11.5 減少 API 使用量

- 先挑少量資料測試 Prompt。
- 以批次方式處理候選資料，但每筆結果仍要能獨立驗證。
- 避免重複送出已處理資料。
- 記錄處理狀態與錯誤。
- 先確認當下 API 配額、速率限制與模型政策。

---

# 12. Day 4：SQLite 資料庫與 Streamlit 介面

## 12.1 建議正式資料表欄位

可建立 `history_events` 資料表：

| 欄位 | 建議型態 | 說明 |
|---|---|---|
| `id` | INTEGER PRIMARY KEY | 唯一識別碼 |
| `month` | INTEGER | 月份 |
| `day` | INTEGER | 日期 |
| `event_year` | INTEGER | 事件年份，可為空 |
| `category` | TEXT | `world_history` 或 `taiwan_history` |
| `event_type` | TEXT | 八種事件類型之一 |
| `title` | TEXT | 標題 |
| `description` | TEXT | 摘要 |
| `date_type` | TEXT | 日期性質 |
| `historical_significance` | TEXT | 歷史重要性說明 |
| `discovery_value` | TEXT | 探索價值 |
| `total_score` | INTEGER | 總分 |
| `recommendation` | TEXT | AI 收錄建議 |
| `review_status` | TEXT | 人工審核狀態 |
| `source_name` | TEXT | 來源名稱 |
| `source_url` | TEXT | 來源網址 |
| `review_notes` | TEXT | 審核備註 |

趣味日可使用獨立資料表 `fun_days`，或在同一資料庫內使用獨立 `category` 管理。MVP 若資料少，獨立 JSON 讀取也可先行展示；正式版本再整合入 SQLite。

## 12.2 正式展示查詢條件

查詢某月某日資料時，必須限制：

```sql
WHERE month = ?
  AND day = ?
  AND review_status = 'approved'
```

並依照 `category` 分成世界歷史與台灣歷史。

不可只依 `recommendation = 'include'` 顯示，因為 AI 推薦不等於人工核准。

## 12.3 Streamlit 介面規劃

主要元件：
- 專案標題：時光便利貼 Today in History。
- 月份下拉選單。
- 日期下拉選單。
- 三張主要內容卡片。
- 每張卡片顯示標題、摘要、年份（有資料才顯示）與來源。
- 沒有核准資料時顯示友善的空狀態訊息，不可用未審核資料假裝正式內容。

## 12.4 視覺風格

方向：復古、療癒、可愛，像翻閱一頁每日手帳或貼在牆上的紙本便利貼。

色彩：

| 色彩 | 色碼 | 用途 |
|---|---|---|
| 深咖啡 | `#49352B` | 主文字、標題 |
| 奶油白 | `#F3E8D5` | 背景 |
| 焦糖色 | `#B98B60` | 重點與裝飾 |
| 鼠尾草綠 | `#A7B39A` | 柔和輔助色 |

裝飾方向：
- 紙張紋理。
- 手寫風格日期標籤。
- 紙膠帶、迴紋針、郵票或便條紙元素。
- 柔和的小插畫。
- 卡片之間保留留白，避免畫面過度擁擠。

版面以手機比例呈現，但透過電腦瀏覽器操作與展示。

---

# 13. Day 5：整合、測試與成果展示

## 13.1 功能測試清單

### 日期選擇
- [ ] 月份下拉選單正常。
- [ ] 日期下拉選單正常。
- [ ] 2 月 29 日有合理處理。
- [ ] 不會選出無效日期，例如 2 月 30 日。

### 資料蒐集
- [ ] Wikipedia 英文資料可取得。
- [ ] Wikipedia 中文資料可取得。
- [ ] 台灣資料來源可連線。
- [ ] API 失敗時有錯誤訊息。
- [ ] 原始 JSON 可正常儲存。
- [ ] 不會因來源資料缺少欄位而整支程式崩潰。

### AI 整理
- [ ] Gemini API Key 從 `.env` 讀取。
- [ ] Prompt 正確載入。
- [ ] AI 輸出可解析為 JSON。
- [ ] 分類 ID 正確。
- [ ] 五項分數與總分一致。
- [ ] AI 不會自行核准資料。
- [ ] 日期不完整時不會進入正式展示。

### 資料庫
- [ ] SQLite 可建立。
- [ ] 正式資料可寫入。
- [ ] 可依月份與日期查詢。
- [ ] 只顯示 `approved` 資料。
- [ ] 不會重複寫入相同資料。

### 介面
- [ ] 三大內容區塊顯示正常。
- [ ] 沒有資料時有友善提示。
- [ ] 長標題與長摘要不會破版。
- [ ] 來源資訊可閱讀或點擊。
- [ ] 色彩與卡片樣式一致。

## 13.2 展示流程建議

1. 先介紹專案發想與使用情境。
2. 展示選擇月份、日期的操作。
3. 展示世界歷史卡片。
4. 展示台灣歷史卡片。
5. 展示趣味內容卡片。
6. 說明資料從 API 蒐集、AI 整理、人工審核，到 SQLite 儲存的流程。
7. 展示 Prompt 如何避免 AI 亂猜日期與自動核准。
8. 說明目前完成範圍與未來擴充方向。

---

# 14. 五天開發排程總表

| 天數 | 工作項目 | 主要產出 |
|---|---|---|
| Day 1 | 環境設定、資料夾、套件、測試 | 可執行的 Python／Streamlit 專案 |
| Day 2 | 世界歷史、台灣歷史、趣味日資料蒐集 | 原始 JSON 資料與蒐集程式 |
| Day 3 | Gemini API、Prompt、JSON 驗證 | AI 整理與分類流程 |
| Day 4 | SQLite、Streamlit、CSS | 可查詢的每日內容介面 |
| Day 5 | 整合測試、修正、展示準備 | 可展示 MVP 與專題說明 |

## 14.1 目前進度紀錄

| 項目 | 狀態 |
|---|---|
| 專案名稱與方向 | 已確認 |
| 三大內容區塊 | 已確認 |
| 八種歷史分類 | 已確認 |
| 評分與收錄規則 | 已規劃 |
| 人工審核與日期限制 | 已規劃 |
| Day 1 環境設定 | 使用者已確認完成 |
| Wikipedia 中英文蒐集器 | 使用者已確認測試成功 |
| Prompt 檔案建立 | 使用者已確認完成 |
| Prompt 增加 recommendation 欄位 | 使用者已確認完成 |
| Prompt 日期完整度限制 | 尚待使用者確認是否已完成最後四項補充 |
| 台灣歷史蒐集程式 | 已提供程式；實際執行結果待確認 |
| 趣味日蒐集器 | 尚待開發 |
| Gemini API 整合 | 尚待開發 |
| SQLite | 尚待開發 |
| Streamlit 完整介面 | 尚待開發 |
| 最終整合測試 | 尚待執行 |

---

# 15. 風險、品質與維護原則

## 15.1 來源與事實風險

- API 資料可能缺欄位、格式變動或暫時無法連線。
- Wikipedia 條目可能不是最適合的最終引用來源。
- 文化資產登錄日期不等於歷史事件日期。
- 文化記憶資料的日期欄位可能代表不同意義。
- AI 可能把推論寫成事實，必須保留來源並人工審核。

## 15.2 資料品質原則

每筆正式資料應具備：
- 清楚的標題。
- 可理解的摘要。
- 正確的內容分類。
- 可追溯的來源名稱與網址。
- 可確認的事件日期。
- 人工核准狀態。

## 15.3 API 與安全

- API Key 只放 `.env`。
- 不把 `.env` 上傳到版本控制。
- 不在公開畫面或錯誤訊息中顯示 API Key。
- 對網路請求設定 timeout。
- 對 HTTP 錯誤、JSON 解析錯誤及模型輸出錯誤加入例外處理。
- 注意資料來源授權與 API 使用規範。

## 15.4 MVP 優先順序

如果時間不足，依序確保：
1. 日期選擇與介面可運作。
2. 至少有少量通過人工審核的展示資料。
3. 三大內容區塊能正常顯示。
4. 資料來源與審核狀態正確。
5. AI 整理流程可展示。
6. 再逐步擴充全年資料量與美術細節。

不要為了追求資料筆數而犧牲日期與來源正確性。

---

# 16. 未來可擴充功能

MVP 完成後，可考慮：
- 搜尋事件關鍵字。
- 收藏喜歡的歷史便利貼。
- 分享每日內容。
- 顯示更多同日事件。
- 依事件類型篩選。
- 加入時間軸或人物介紹。
- 加入每日推播或電子郵件摘要。
- 建立人工審核後台。
- 顯示資料來源與查證說明。
- 支援多語言內容。
- 加入使用者回饋與錯誤回報。

以上均屬後續擴充，不應影響五天 MVP 的主要交付。

---

# 17. 專案完成定義（Definition of Done）

當以下條件達成，即可視為 MVP 完成：

1. 使用者能在 Streamlit 頁面選擇月份與日期。
2. 頁面能顯示世界歷史、台灣歷史與趣味內容三個區塊。
3. 顯示資料具有可追溯來源。
4. 正式展示只使用人工核准且日期完整的資料。
5. 原始資料與正式資料分開保存。
6. Gemini 能依 Prompt 整理至少一批候選資料，Python 能驗證輸出。
7. API Key 不會硬編碼或公開。
8. 專案能在指定虛擬環境中重新執行。
9. 有基本錯誤處理與測試紀錄。
10. 能清楚說明資料蒐集、AI 整理、人工審核與展示的完整流程。

---

# 附錄 A：常用終端機指令

啟用虛擬環境：

```bash
source venv/bin/activate
```

安裝套件：

```bash
pip install requests pandas google-genai python-dotenv streamlit
```

更新 requirements：

```bash
pip freeze > requirements.txt
```

執行台灣資料蒐集：

```bash
python collect_taiwan.py
```

執行 Streamlit：

```bash
streamlit run app.py
```

離開虛擬環境：

```bash
deactivate
```

# 附錄 B：重要網址

- Wikipedia On This Day API 說明：https://en.wikipedia.org/api/rest_v1/
- 文化部文化資產局史蹟資料集：https://data.gov.tw/dataset/114131
- 文化部文化資產局 JSON：https://data.boch.gov.tw/opendata/v2/assetsCase/3.2.json
- 國家文化記憶庫：https://memory.culture.tw/
- 國家記憶圖書館故事資料集：https://data.gov.tw/dataset/24967
- Google AI for Developers：https://ai.google.dev/
- Streamlit 文件：https://docs.streamlit.io/
- Python 文件：https://docs.python.org/3/

---

**文件備註：** 本文件整合目前專案討論中已確認的需求、流程、技術選擇與程式規劃。凡標示「待確認」或「待測試」者，代表尚不能視為已完成；正式資料仍須依來源與人工審核結果決定是否展示。
