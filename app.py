import streamlit as st

st.set_page_config(
    page_title="幼儿数学个性化学习平台",
    page_icon="📘",
    layout="wide"
)

st.title("幼儿数学个性化学习平台")
st.subheader("基于知识图谱与推荐算法的自适应学习系统")

st.markdown("""
### 系统功能概览
- 📊 学习状态监测与分析  
- 🧠 数学知识图谱可视化  
- 🎯 个性化学习路径推荐  
- 📚 学习资源智能匹配  

请通过左侧导航栏进入各功能模块。
""")

st.info("本系统为本科毕业设计演示系统，数据为实验数据。")
