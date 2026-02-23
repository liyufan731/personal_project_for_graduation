import streamlit as st

if "user_id" not in st.session_state:
    st.switch_page("pages/0_登录.py")

st.title("📘 开始学习")
st.write("这里写你的学习内容")