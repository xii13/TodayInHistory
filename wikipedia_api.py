import requests

# Accept-Language 設為 zh-TW：請 Wikipedia 直接回傳台灣繁體與台灣用詞
HEADERS = {"User-Agent": "TodayInHistory/1.0 (student project)", "Accept-Language": "zh-TW"}

# Wikipedia 的類別名稱 → 我們的 kind
KINDS = {"events": "event", "births": "birth", "deaths": "death"}


def find_source_url(pages):
    """取第一個「不是年份頁」的相關條目網址；全部都是年份頁就用第一個。"""
    for page in pages:
        title = page["title"]
        if title.endswith("年") and title[:-1].isdigit():
            continue  # 跳過「2019年」這種年份頁
        return page["content_urls"]["desktop"]["page"]
    if pages:
        return pages[0]["content_urls"]["desktop"]["page"]
    return ""


def get_onthisday(month, day):
    """即時取得某月某日的 Wikipedia「歷史上的今天」，回傳整理好的清單。"""
    url = f"https://zh.wikipedia.org/api/rest_v1/feed/onthisday/all/{month:02d}/{day:02d}"
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()  # 網站回應錯誤時直接報錯
    data = response.json()

    records = []
    for key, kind in KINDS.items():
        for item in data.get(key, []):
            pages = item.get("pages", [])
            source_url = find_source_url(pages)
            if source_url == "":
                continue  # 沒有來源網址的資料不要
            records.append({
                "id": len(records),  # 流水號，讓 AI 回傳時可以對回原始資料
                "year": item.get("year"),
                "kind": kind,
                "text": item.get("text", ""),
                "source_url": source_url,
                # 相關條目名稱（例如「美麗島事件」），讓 AI 能用大家熟悉的名稱命名
                "pages": [page.get("normalizedtitle", page["title"]) for page in pages],
            })
    return records


# 直接執行這個檔案時，印出 12/9 的資料做測試
if __name__ == "__main__":
    records = get_onthisday(12, 9)
    print("總共", len(records), "筆")
    for record in records[:3]:
        print(record)
