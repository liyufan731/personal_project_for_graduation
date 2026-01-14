import streamlit as st
from service.recommend_service import get_today_recommendation

# 登录态校验
if "user_id" not in st.session_state:
    st.switch_page("pages/0_登录.py")

st.title("🏠 系统首页")

st.write(f"当前用户：{st.session_state['username']}")
st.markdown("---")

st.subheader("📌 今日推荐学习内容")

recommendations = get_today_recommendation(st.session_state["user_id"])

if not recommendations:
    st.info("今日暂无推荐内容")
else:
    for item in recommendations:
        st.markdown(f"""
        **{item['title']}**  
        难度等级：{item['difficulty']}
        """)

        if st.button(
            f"开始学习：{item['knowledge_id']}",
            key=item["knowledge_id"]
        ):
            st.session_state["current_knowledge"] = item
            st.switch_page("pages/2_开始学习.py")
