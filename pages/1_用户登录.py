import streamlit as st

st.title("用户登录")

with st.form("login_form"):
    username = st.text_input("用户名")
    password = st.text_input("密码", type="password")
    submit = st.form_submit_button("登录")

if submit:
    if username and password:
        st.success(f"欢迎你，{username}")
        st.session_state["user"] = username
    else:
        st.error("请输入用户名和密码")
