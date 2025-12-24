import streamlit as st

st.title("学习资源中心")

resource_type = st.selectbox(
    "资源类型",
    ["动画视频", "互动游戏", "练习题", "教学图片"]
)

st.subheader("资源列表")

st.markdown("""
- 🎬 数量认识动画  
- 🎮 数字配对小游戏  
- 📝 5以内数数练习  
""")

st.info("资源与知识点通过 knowledge_id 进行关联")
