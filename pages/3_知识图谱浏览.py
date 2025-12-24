import streamlit as st

st.title("数学知识图谱")

st.markdown("### 选择数学领域")
domain = st.selectbox(
    "数学领域",
    ["数与数量", "图形与空间", "时间与顺序", "测量", "分类与统计", "逻辑推理"]
)

st.info(f"当前展示领域：{domain}")

st.markdown("""
- 知识点之间存在 **前置依赖关系**
- 推荐路径基于知识图谱结构生成
""")

st.warning("此处可接入 Neo4j 查询与可视化结果")
