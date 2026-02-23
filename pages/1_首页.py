import streamlit as st

# 登录态校验（非常关键）
if "user_id" not in st.session_state:
    st.warning("请先登录")
    st.switch_page("pages/0_登录.py")

st.set_page_config(page_title="首页")

st.title("🏠 系统首页")

st.write(f"当前用户：{st.session_state['username']}")
st.write(f"年龄：{st.session_state['age']}")

st.markdown("---")

if st.button("开始学习"):
    st.switch_page("pages/2_开始学习.py")

if st.button("查看学习记录"):
    st.switch_page("pages/3_学习记录.py")

if st.button("退出登录"):
    st.session_state.clear()
    st.switch_page("pages/0_登录.py")