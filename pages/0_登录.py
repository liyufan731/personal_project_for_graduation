import streamlit as st
from service.user_service import login_or_register

st.set_page_config(page_title="登录", layout="centered")
st.title("👶 幼儿数学学习平台")

# 如果已经登录，直接跳首页
if "user_id" in st.session_state:
    st.switch_page("pages/1_首页.py")

username = st.text_input("请输入幼儿姓名")
age = st.number_input("年龄（首次使用填写）", 3, 6, step=1)

if st.button("进入系统"):
    try:
        result = login_or_register(username, age)

        st.session_state["user_id"] = result["user_id"]
        st.session_state["username"] = result["username"]
        st.session_state["age"] = result["age"]

        st.success("登录成功")
        st.switch_page("pages/1_首页.py")

    except Exception as e:
        st.error(str(e))

