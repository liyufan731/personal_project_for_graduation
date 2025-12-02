# import streamlit as st
# st.sidebar.title("幼儿数学个性化学习平台")
# page = st.sidebar.radio(
#     "选择页面",
#     ["首页", "用户管理", "知识图谱", "开始学习", "推荐系统", "学习记录"]
# )
#
#
import streamlit as st
import sqlite3
from neo4j import GraphDatabase

st.set_page_config(page_title="幼儿数学学习平台", layout="wide")

# 侧边栏
page = st.sidebar.selectbox("📌 功能模块",
                            ["首页", "知识图谱", "推荐系统", "学习记录"])

# 首页
if page == "首页":
    st.title("幼儿数学个性化学习平台")
    st.write("欢迎使用本系统！")

# 知识图谱
elif page == "知识图谱":
    st.header("📚 数学知识图谱")
    # 可加入 graphviz 图谱展示

# 推荐系统
elif page == "推荐系统":
    st.header("🎯 个性化推荐")
    # 展示推荐资源

# 学习记录
elif page == "学习记录":
    st.header("📈 学习行为分析")
    # 展示 SQLite 查询结果
