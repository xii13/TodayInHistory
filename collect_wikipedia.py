import hashlib
import json
import time
from pathlib import Path

import requests

HEADERS = {"User-Agent": "TodayInHistory/1.0 (student project)"}

# Wikipedia 的類別名稱 → 我們的 kind
KINDS = {"events": "event", "births": "birth", "deaths": "death"}


def collect(month, day):
    """抓取某月某日的 Wikipedia「歷史上的今天」，存成 JSON 檔。"""
    output_path = Path("data/raw") / f"wikipedia_{month:02d}_{day:02d}_zh.json"
    if output_path.exists():
        print(f"{month}/{day} 已經有檔案，跳過")
        return

    url = f"https://zh.wikipedia.org/api/rest_v1/feed/onthisday/all/{month:02d}/{day:02d}"
    response = requests.get(url, headers=HEADERS, timeout=20)
    if response.status_code != 200:
        print(f"{month}/{day} 抓取失敗（狀態碼 {response.status_code}），先跳過")
        return
    data = response.json()

    records = []
    for key, kind in KINDS.items():
        for item in data.get(key, []):
            year = item.get("year")
            text = item.get("text", "")
            # 來源網址：取第一個「不是年份頁」的相關條目
            pages = item.get("pages", [])
            source_url = ""
            for page in pages:
                title = page["title"]
                if title.endswith("年") and title[:-1].isdigit():
                    continue  # 跳過「2019年」這種年份頁
                source_url = page["content_urls"]["desktop"]["page"]
                break
            # 如果全部都是年份頁，就用第一個
            if source_url == "" and pages:
                source_url = pages[0]["content_urls"]["desktop"]["page"]

            # 用日期＋年份＋內容算出固定的 id（同一筆資料每次算出來都一樣）
            id_text = f"{month}-{day}-{year}-{text}"
            record_id = "wiki-zh-" + hashlib.md5(id_text.encode("utf-8")).hexdigest()[:10]

            record = {
                "id": record_id,
                "source": "wikipedia",
                "language": "zh",
                "month": month,
                "day": day,
                "year": year,
                "kind": kind,
                "text": text,
                "related_pages": [page.get("normalizedtitle", page["title"]) for page in pages],
                "source_url": source_url,
            }
            records.append(record)

    # 存成 JSON 檔
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
    print(f"{month}/{day} 已儲存 {len(records)} 筆：{output_path}")


month = 12
for day in range(1, 32):
    collect(month, day)
    time.sleep(1)  # 每天之間等 1 秒，避免太頻繁連線
