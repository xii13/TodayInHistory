import calendar
from datetime import date

import streamlit as st

import ai_helper
import wikipedia_api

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

# 即時取得這一天的 Wikipedia 資料（事件、出生、逝世），交給 Gemini 整理
records = wikipedia_api.get_onthisday(month, day)
with st.spinner("AI 整理中，請稍候..."):
    results = ai_helper.organize_history(records)  # 已依總分由高到低排序

sections = {
    "世界歷史": [r for r in results if r["region"] == "world"],
    "台灣歷史": [r for r in results if r["region"] == "taiwan"],
    "今日有點不一樣": [],  # S7 再加入趣味日
}

with widget:
    st.subheader(f"{month} 月 {day} 日")
    st.caption("時光便利貼 Today in History")
    for section, items in sections.items():
        st.markdown(f'<span class="section-tag">{section}</span>', unsafe_allow_html=True)
        if items:
            top = items[0]  # 每個區塊只顯示總分最高的 1 則
            year_text = f"{top['year']} · " if top["year"] else ""
            st.markdown(f"**{year_text}{top['title']}**")
            st.write(top["description"])
        else:
            st.write("內容整理中，敬請期待！")
