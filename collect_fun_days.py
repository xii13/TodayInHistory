import json

# 把人工整理的趣味日，轉成和 AI 整理後資料相同的格式，才能用 review.py 審核
with open("data/fun_days.json", encoding="utf-8") as file:
    fun_days = json.load(file)

records = []
for item in fun_days:
    record = {
        "id": item["id"], "source": item["source_name"],
        "month": item["month"], "day": item["day"], "year": None,  # 趣味日沒有年份
        "kind": "fun_day", "region": "fun", "event_type": item["event_type"],
        "title": item["title"], "description": item["description"], "discovery_value": "",
        "date_type": "event", "total_score": 0, "recommendation": "include",
        "review_status": item["review_status"], "review_notes": item["review_notes"],
        "source_text": f"{item['source_name']}：{item['source_url']}",  # 審核時顯示來源
        "source_url": item["source_url"],
    }
    records.append(record)

with open("data/processed/fun_days.json", "w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=2)
print("已轉換", len(records), "筆趣味日")
