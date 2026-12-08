import calendar
from datetime import date

import streamlit as st

today = date.today()

st.title("時光便利貼 Today in History")
st.write("選擇一個日期，看看歷史上的今天發生了什麼事。")

month = st.selectbox("月份", list(range(1, 13)), index=today.month - 1)
days_in_month = calendar.monthrange(2024, month)[1]
default_day = min(today.day, days_in_month)
day = st.selectbox("日期", list(range(1, days_in_month + 1)), index=default_day - 1)

st.write(f"{month} 月 {day} 日")
