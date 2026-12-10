import calendar
import json
import random
from datetime import date
from pathlib import Path

import streamlit as st

import ai_helper
import fun_search
import wikipedia_api


FUN_ERROR = "趣味日暫時無法整理，請稍後再試。"  # 趣味日失敗時的提示


def load_day(month, day):
    """讀取或整理某一天的內容。回傳（結果清單, 錯誤提示清單）。"""
    # 快取：這一天整理過就直接讀檔，沒有才即時抓取並交給 Gemini 整理
    cache_path = Path("data/cache") / f"{month:02d}_{day:02d}.json"
    errors = []  # 畫面上要顯示的錯誤提示
    if cache_path.exists():
        with open(cache_path, encoding="utf-8") as file:
            results = json.load(file)
    else:
        results = []
        with st.spinner("整理中，請稍候..."):
            try:
                records = wikipedia_api.get_onthisday(month, day)  # 事件、出生、逝世
                results = ai_helper.organize_history(records)  # 已依總分由高到低排序
            except Exception as error:  # 失敗時不讓程式當掉，改成顯示提示
                print("歷史整理失敗：", error)  # 詳細原因印在終端機
                errors.append("歷史內容暫時無法整理（AI 可能太忙），請稍後再試。")
            try:
                search_results = fun_search.search_fun_days(month, day)
                results = results + ai_helper.organize_fun(month, day, search_results)  # 兩份結果接在一起
            except Exception as error:
                print("趣味日整理失敗：", error)
                errors.append(FUN_ERROR)
        if results and not errors:  # 全部成功才存檔，避免存到缺一半的結果
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            with open(cache_path, "w", encoding="utf-8") as file:
                json.dump(results, file, ensure_ascii=False, indent=2)
    return results, errors


today = date.today()

with open("style.css", encoding="utf-8") as file:
    st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)

# 手機狀態列（裝飾用）
st.markdown('<div class="status-bar"><span>9:41</span><span>▂▄▆█ 🔋</span></div>', unsafe_allow_html=True)

# 先預留小工具的位置，等選好日期再填入內容
widget = st.container(key="widget")

col_month, col_day = st.columns(2)

with col_month:
    month = st.selectbox("月份", list(range(1, 13)), index=today.month - 1)

days_in_month = calendar.monthrange(2024, month)[1]
default_day = min(today.day, days_in_month)

with col_day:
    day = st.selectbox("日期", list(range(1, days_in_month + 1)), index=default_day - 1)

clicked = st.button("🔍", key="query", help="查詢")  # 外觀在 style.css 改成小圓圈

# 剛打開網頁（還沒查過）或按下「查詢」時，才讀取或整理資料；只改選單不會重新抓
if "query_date" not in st.session_state or clicked:
    st.session_state.query_date = (month, day)
    st.session_state.results, st.session_state.errors = load_day(month, day)
    random.shuffle(st.session_state.results)  # 打亂順序：每次查詢，各區顯示的那一則都可能不同
query_month, query_day = st.session_state.query_date
results = st.session_state.results
errors = st.session_state.errors

sections = {
    "世界歷史": [r for r in results if r["region"] == "world"],
    "台灣歷史": [r for r in results if r["region"] == "taiwan"],
    "今日有點不一樣": [r for r in results if r["region"] == "fun"],
}

with widget:
    st.subheader(f"{query_month} 月 {query_day} 日")  # 顯示「查詢的日期」，不是選單目前的日期
    st.caption("時光便利貼 Today in History")
    for message in errors:
        st.warning(message)
    for section, items in sections.items():
        st.markdown(f'<span class="section-tag">{section}</span>', unsafe_allow_html=True)
        if items:
            best = max(r["total_score"] for r in items)  # 這一區的最高分
            choices = [r for r in items if r["total_score"] >= best - 2]  # 只留跟最高分差 2 分以內的
            top = choices[0]  # 每個區塊只顯示 1 則（查詢時已打亂順序，所以是隨機的一則）
            year_text = f"{top['year']} · " if top["year"] else ""
            st.markdown(f"**{year_text}{top['title']}**")
            st.write(top["description"])
        elif section == "今日有點不一樣" and FUN_ERROR not in errors:
            st.write("今日不有趣...")  # 搜尋成功，但 AI 判斷當天沒有趣味日
        else:
            st.write("內容整理中，敬請期待！")
