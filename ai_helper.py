import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

# 依序嘗試的模型（都是免費模型）：第一個失敗（例如 503 太忙）就換下一個
MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]

EVENT_TYPES = [
    "politics_society", "science_technology", "people", "culture_entertainment",
    "sports", "business_brand", "disasters_special", "curious_history",
]
SCORE_KEYS = [
    "historical_significance", "knowledge_value", "story_value",
    "uniqueness", "public_relevance",
]


def check_item(item, raw_by_id):
    """檢查 AI 回傳的一筆資料，回傳問題清單（沒有問題就是空清單）。"""
    for key in ["id", "title", "description", "region", "event_type", "scores"]:
        if key not in item:
            return [f"缺少欄位 {key}"]  # 欄位不齊，後面的檢查就不做了

    problems = []
    if item["id"] not in raw_by_id:
        problems.append(f"id 不存在：{item['id']}")
    if item["region"] not in ["world", "taiwan"]:
        problems.append(f"region 不正確：{item['region']}")
    if item["event_type"] not in EVENT_TYPES:
        problems.append(f"event_type 不正確：{item['event_type']}")
    for key in SCORE_KEYS:
        if item["scores"].get(key) not in [0, 1, 2]:
            problems.append(f"分數 {key} 不是 0、1、2")
    return problems


def merge_results(records, items):
    """驗證 AI 的結果，和原始資料合併，計算總分並排序。"""
    raw_by_id = {record["id"]: record for record in records}
    results = []
    used_ids = []

    for item in items:
        problems = check_item(item, raw_by_id)
        if item.get("id") in used_ids:
            problems.append("id 重複")
        if problems:
            print("捨棄一筆：", "；".join(problems))
            continue
        used_ids.append(item["id"])

        if len(item["description"]) > 30:  # 超過字數仍保留，只印出提醒
            print(f"提醒：說明超過 30 字（{len(item['description'])} 字）：{item['description']}")

        raw = raw_by_id[item["id"]]
        title = item["title"]
        # 人物的標題由程式補上「出生」或「逝世」，不靠 AI 記得寫
        if raw["kind"] == "birth" and "出生" not in title:
            title += "出生"
        elif raw["kind"] == "death" and "逝世" not in title:
            title += "逝世"
        results.append({
            "year": raw["year"],              # 年份、原文、網址都來自原始資料，AI 碰不到
            "title": title,
            "description": item["description"],
            "event_type": item["event_type"],
            "region": item["region"],
            "scores": item["scores"],
            "total_score": sum(item["scores"][key] for key in SCORE_KEYS),
            "source_text": raw["text"],
            "source_url": raw["source_url"],
        })

    results.sort(key=lambda r: r["total_score"], reverse=True)  # 總分高的排前面
    return results


def merge_fun_results(search_results, items):
    """驗證 AI 挑出的趣味日，補上來源資料，計算總分並排序。"""
    raw_by_id = {result["id"]: result for result in search_results}
    results = []
    used_titles = []

    for item in items:
        problems = []
        for key in ["id", "title", "description", "scores"]:
            if key not in item:
                problems.append(f"缺少欄位 {key}")
        if not problems:
            if item["id"] not in raw_by_id:
                problems.append(f"id 不存在：{item['id']}")
            if item["title"] in used_titles:
                problems.append("節日重複")  # 同一個 id 可以出現多次，但節日不能重複
            for key in SCORE_KEYS:
                if item["scores"].get(key) not in [0, 1, 2]:
                    problems.append(f"分數 {key} 不是 0、1、2")
        if problems:
            print("捨棄一筆趣味日：", "；".join(problems))
            continue
        used_titles.append(item["title"])

        raw = raw_by_id[item["id"]]
        results.append({
            "year": None,                     # 趣味日沒有年份
            "title": item["title"],
            "description": item["description"],
            "event_type": "fun_day",
            "region": "fun",
            "scores": item["scores"],
            "total_score": sum(item["scores"][key] for key in SCORE_KEYS),
            "source_text": raw["text"],       # 搜尋結果的摘要與網址，AI 碰不到
            "source_url": raw["source_url"],
        })

    results.sort(key=lambda r: r["total_score"], reverse=True)
    return results


def ask_gemini(prompt_path, data_text):
    """把 Prompt 和資料送給 Gemini，回傳讀成 Python 資料的 JSON 結果。"""
    load_dotenv()  # 從 .env 讀取 API Key
    # timeout：最多等 120 秒（單位是毫秒）
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"),
                          http_options=types.HttpOptions(timeout=120000))

    with open(prompt_path, encoding="utf-8") as file:
        prompt = file.read()

    for model in MODELS:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt + data_text,
                # 要求 Gemini 直接回傳 JSON 格式
                config=types.GenerateContentConfig(response_mime_type="application/json"),
            )
            return json.loads(response.text)  # 成功就直接回傳，不再試下一個
        except Exception as error:
            print(f"{model} 失敗：{error}")
            last_error = error
    raise last_error  # 全部模型都失敗，把最後的錯誤交給 app.py 處理


def organize_history(records):
    """把一天的 Wikipedia 資料送給 Gemini，回傳整理、驗證、排序後的結果。"""
    items = ask_gemini("prompts/history_prompt.txt", json.dumps(records, ensure_ascii=False))
    return merge_results(records, items)


def organize_fun(month, day, search_results):
    """把趣味日的搜尋結果送給 Gemini，回傳挑選、驗證、排序後的結果。"""
    data_text = f"指定日期：{month} 月 {day} 日\n" + json.dumps(search_results, ensure_ascii=False)
    items = ask_gemini("prompts/fun_prompt.txt", data_text)
    return merge_fun_results(search_results, items)


# 直接執行這個檔案時，整理 12/9 的資料做測試
if __name__ == "__main__":
    import wikipedia_api

    records = wikipedia_api.get_onthisday(12, 9)
    print("送出", len(records), "筆，等待 Gemini 整理...")
    for result in organize_history(records):
        print(f"[{result['region']}] {result['total_score']} 分｜{result['year']} · {result['title']}")
        print("    ", result["description"])
