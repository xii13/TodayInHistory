import calendar

from ddgs import DDGS


def search_fun_days(month, day):
    """用 ddgs 搜尋某月某日的趣味節日，回傳搜尋結果清單。"""
    month_name = calendar.month_name[month]  # 例如 12 → "December"
    query = f"{month_name} {day} fun holidays"  # 搜「趣味節日」，避免搜到國慶日
    results = DDGS().text(query, max_results=10, backend="yahoo")  # 只用 yahoo（duckduckgo 引擎常常搜不到）
    results = [r for r in results if r["href"].startswith("https")]  # 只留完整、安全的網址，可當來源

    # 整理成和 Wikipedia 資料類似的格式，id 讓 AI 回傳時可以對回搜尋結果
    return [
        {"id": i, "title": r["title"], "text": r["body"], "source_url": r["href"]}
        for i, r in enumerate(results)
    ]


# 直接執行這個檔案時，搜尋 12/9 做測試
if __name__ == "__main__":
    for result in search_fun_days(12, 9):
        print(result["id"], result["title"])
        print("   ", result["text"][:80])
        print("   ", result["source_url"])
