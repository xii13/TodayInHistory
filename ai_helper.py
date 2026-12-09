import json
import os

from dotenv import load_dotenv
from google import genai

MODEL = "gemini-3.1-flash-lite"

EVENT_TYPES = [
    "politics_society", "science_technology", "people", "culture_entertainment",
    "sports", "business_brand", "disasters_special", "curious_history",
]
SCORE_KEYS = [
    "historical_significance", "knowledge_value", "story_value",
    "uniqueness", "public_relevance",
]


def check_item(item):
    """檢查 AI 輸出的一筆資料，回傳問題清單（沒有問題就是空清單）。"""
    problems = []

    for key in ["id", "title", "description", "region", "event_type", "date_type", "scores"]:
        if key not in item:
            problems.append(f"缺少欄位 {key}")
    if problems:
        return problems  # 欄位不齊，後面的檢查就不做了

    if item["region"] not in ["taiwan", "world"]:
        problems.append(f"region 不正確：{item['region']}")
    if item["event_type"] not in EVENT_TYPES:
        problems.append(f"event_type 不正確：{item['event_type']}")
    if item["date_type"] not in ["event", "publication", "unknown"]:
        problems.append(f"date_type 不正確：{item['date_type']}")
    for key in SCORE_KEYS:
        if item["scores"].get(key) not in [0, 1, 2]:
            problems.append(f"分數 {key} 不是 0、1、2")
    if len(item["title"]) > 15:
        problems.append(f"標題超過 15 字（{len(item['title'])} 字）")
    if len(item["description"]) > 20:
        problems.append(f"說明超過 20 字（{len(item['description'])} 字）")

    return problems

# 從 .env 讀取 API Key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 讀取 Prompt 與原始資料
with open("prompts/history_filter_prompt.txt", encoding="utf-8") as file:
    prompt = file.read()
with open("data/raw/wikipedia_12_09_zh.json", encoding="utf-8") as file:
    records = json.load(file)

# 測試：先送前 3 筆
batch = records[:3]
response = client.models.generate_content(
    model=MODEL,
    contents=prompt + json.dumps(batch, ensure_ascii=False),
)

# 驗證 1：回傳內容能不能讀成 JSON
try:
    results = json.loads(response.text)
except json.JSONDecodeError:
    print("AI 回傳的不是合法 JSON，原始內容如下：")
    print(response.text)
    results = []

# 驗證 2：id 有沒有漏掉或多出來
input_ids = [record["id"] for record in batch]
output_ids = [item.get("id") for item in results]
print("缺少的 id：", [i for i in input_ids if i not in output_ids])
print("多出的 id：", [i for i in output_ids if i not in input_ids])

# 驗證 3：逐筆檢查內容
for item in results:
    problems = check_item(item)
    if problems:
        print("✗", item.get("id"), problems)
    else:
        print("✓", item["id"], item["title"], "／", item["description"])
