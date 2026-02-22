import streamlit as st
from service.learning_service import record_learning

if "user_id" not in st.session_state:
    st.switch_page("pages/0_登录.py")

if "current_knowledge" not in st.session_state:
    st.switch_page("pages/1_首页.py")

knowledge = st.session_state["current_knowledge"]

st.title("📘 开始学习")

st.write("知识点：", knowledge["title"])
st.write("难度：", knowledge["difficulty"])

if st.button("完成学习"):
    try:
        record_learning(
            user_id=st.session_state["user_id"],
            knowledge_id=knowledge["knowledge_id"]
        )

        st.success("学习记录已保存")
        del st.session_state["current_knowledge"]
        st.switch_page("pages/1_首页.py")

    except Exception as e:
        st.error(str(e))
