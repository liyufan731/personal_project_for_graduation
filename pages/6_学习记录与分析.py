import streamlit as st

st.title("学习记录与分析")

st.subheader("学习历史记录")

st.table({
    "日期": ["2025-12-20", "2025-12-22"],
    "知识点": ["数字1-5", "大小比较"],
    "结果": ["掌握", "需复习"]
})

st.subheader("学习趋势分析")
st.line_chart([10, 20, 35, 50, 65])
