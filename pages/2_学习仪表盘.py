import streamlit as st

st.title("学习仪表盘")

col1, col2, col3 = st.columns(3)

col1.metric("已掌握知识点", "18", "+2")
col2.metric("当前学习阶段", "数与数量")
col3.metric("本周学习时长", "95 分钟")

st.subheader("学习进度概览")
st.progress(0.65)

st.subheader("近期学习建议")
st.success("建议复习：10以内的加法")
