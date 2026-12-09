import calendar
from datetime import date

import streamlit as st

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

# 即時取得這一天的 Wikipedia 資料（事件、出生、逝世）
records = wikipedia_api.get_onthisday(month, day)

# 暫時版本（S2）：世界歷史先顯示第一筆資料的原文，S3 之後改為 AI 整理的結果
sections = {
    "世界歷史": [{"year": e["year"], "title": e["text"], "description": "（尚未經過 AI 整理）"} for e in records[:1]],
    "台灣歷史": [],
    "今日有點不一樣": [],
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
