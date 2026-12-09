import json
import os
import time
from collections import Counter
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL = "gemini-3.1-flash-lite"
BATCH_SIZE = 20    # 每次送給 AI 的筆數
WAIT_SECONDS = 5   # 每批之間等待的秒數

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


def build_record(raw, item, problems):
    """把原始資料和 AI 結果合併成一筆完整資料。"""
    # 總分：只加總合法的分數（0、1、2）
    scores = item.get("scores", {})
    total = 0
    for key in SCORE_KEYS:
        if scores.get(key) in [0, 1, 2]:
            total += scores[key]

    # 收錄建議：依 PRD §4.2 的分數區間
    if total >= 7:
        recommendation = "include"
    elif total >= 5:
        recommendation = "manual_review"
    else:
        recommendation = "exclude"

    # 自動檢查發現的問題，附加在備註後面，交給人工審核
    notes = item.get("review_notes", "")
    if problems:
        notes = (notes + " " if notes else "") + "〔自動檢查〕" + "；".join(problems)

    date_type = item.get("date_type", "unknown")

    return {
        # 來自原始資料（AI 碰不到）
        "id": raw["id"],
        "source": raw["source"],
        "month": raw["month"],
        "day": raw["day"],
        "year": raw["year"],
        "kind": raw["kind"],
        "source_text": raw["text"],
        "source_url": raw["source_url"],
        # 來自 AI
        "title": item.get("title", ""),
        "description": item.get("description", ""),
        "discovery_value": item.get("discovery_value", ""),
        "region": item.get("region", ""),
        "event_type": item.get("event_type", ""),
        "date_type": date_type,
        "scores": scores,
        # 由 Python 產生
        "total_score": total,
        "recommendation": recommendation,
        "review_status": "pending_date_review" if date_type == "unknown" else "pending_review",
        "review_notes": notes,
    }


def process_batch(batch):
    """把一批原始資料送給 AI，驗證並合併後回傳。"""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt + json.dumps(batch, ensure_ascii=False),
    )

    # 驗證 1：回傳內容能不能讀成 JSON
    try:
        results = json.loads(response.text)
    except json.JSONDecodeError:
        print("  AI 回傳的不是合法 JSON，這一批略過。原始內容：")
        print(response.text)
        return []

    # 驗證 2：id 有沒有漏掉或多出來
    input_ids = [record["id"] for record in batch]
    output_ids = [item.get("id") for item in results]
    missing = [i for i in input_ids if i not in output_ids]
    extra = [i for i in output_ids if i not in input_ids]
    if missing:
        print("  缺少的 id：", missing)
    if extra:
        print("  多出的 id：", extra)

    # 驗證 3：逐筆檢查內容，並和原始資料合併
    raw_by_id = {record["id"]: record for record in batch}
    merged = []
    for item in results:
        raw = raw_by_id.get(item.get("id"))
        if raw is None:
            continue  # 多出的 id 上面已經印出，這裡略過
        problems = check_item(item)
        merged.append(build_record(raw, item, problems))
    return merged


# 從 .env 讀取 API Key
load_dotenv()
# timeout：最多等 120 秒（單位是毫秒），避免連線卡住時一直等下去
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"), http_options=types.HttpOptions(timeout=120000))

# 讀取 Prompt
with open("prompts/history_filter_prompt.txt", encoding="utf-8") as file:
    prompt = file.read()


def process_day(raw_path):
    """整理一天的原始資料，存到 data/processed/（同檔名）。"""
    output_path = Path("data/processed") / raw_path.name
    if output_path.exists():
        print(raw_path.name, "已經整理過，跳過")
        return

    with open(raw_path, encoding="utf-8") as file:
        records = json.load(file)
    records = [r for r in records if r["source_url"]]  # 排除沒有來源網址的資料

    # 分批送給 AI
    all_records = []
    for start in range(0, len(records), BATCH_SIZE):
        batch = records[start:start + BATCH_SIZE]
        print(f"{raw_path.name}：處理第 {start + 1}～{start + len(batch)} 筆...")
        try:
            all_records.extend(process_batch(batch))
        except Exception as error:  # AI 沒有回應或出錯：跳過這一批，繼續下一批
            print(f"  第 {start + 1}～{start + len(batch)} 筆 AI 沒有回應，跳過（{type(error).__name__}）")
        time.sleep(WAIT_SECONDS)

    # 有缺漏仍然存檔，但印出少了幾筆
    if len(all_records) < len(records):
        print(f"  注意：{raw_path.name} 少了 {len(records) - len(all_records)} 筆")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(all_records, file, ensure_ascii=False, indent=2)

    # 統計
    print("完成", len(all_records), "筆，已儲存：", output_path)
    print("  收錄建議：", Counter(r["recommendation"] for r in all_records))
    print("  地區：", Counter(r["region"] for r in all_records))


for raw_path in sorted(Path("data/raw").glob("wikipedia_12_*_zh.json")):
    process_day(raw_path)
