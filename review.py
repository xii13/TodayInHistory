import json

import database

INPUT_PATHS = ["data/processed/wikipedia_12_09_zh.json", "data/processed/fun_days.json"]

records = []
for path in INPUT_PATHS:
    with open(path, encoding="utf-8") as file:
        records.extend(json.load(file))  # 把每個檔案的資料接在一起

# 只審核 AI 建議 include 或 manual_review、而且還沒審過的資料，分數高的先
reviewed = database.get_reviewed_ids()
candidates = [r for r in records if r["recommendation"] != "exclude" and r["id"] not in reviewed]
candidates.sort(key=lambda r: (r["region"] == "fun", r["total_score"]), reverse=True)  # 趣味日先，再依分數

print(f"待審核 {len(candidates)} 筆。輸入 y 通過／n 不通過／e 修改後通過／q 離開")

for number, record in enumerate(candidates, start=1):
    print("\n" + "-" * 40)
    print(f"[{number}/{len(candidates)}] {record['month']}/{record['day']} {record['year']} 年"
          f"｜{record['region']}｜{record['total_score']} 分｜{record['recommendation']}")
    print("原文：", record["source_text"])
    print("標題：", record["title"])
    print("說明：", record["description"], f"（{len(record['description'])} 字）")
    if record["date_type"] != "event":
        print("⚠ 日期性質：", record["date_type"])
    if record["review_notes"]:
        print("備註：", record["review_notes"])

    answer = input("> ").strip().lower()

    if answer == "q":
        break
    if answer == "e":
        new_title = input("新標題（Enter 保留原本的，輸入 q 取消這筆）：").strip()
        if new_title.lower() == "q":
            print("已取消，下次會再出現。")
            continue
        new_description = input("新說明（Enter 保留原本的，輸入 q 取消這筆）：").strip()
        if new_description.lower() == "q":
            print("已取消，下次會再出現。")
            continue
        if new_title:
            record["title"] = new_title
        if new_description:
            record["description"] = new_description
        answer = "y"  # 修改後視為通過

    if answer == "y":
        record["review_status"] = "approved"
    elif answer == "n":
        record["review_status"] = "rejected"
    else:
        print("略過，下次會再出現。")
        continue

    database.save_record(record)
    print("已儲存：", record["review_status"])

print("\n審核結束。")
