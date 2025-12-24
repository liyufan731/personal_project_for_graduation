import streamlit as st

st.title("个性化学习推荐")

st.subheader("推荐依据")
st.markdown("""
- 当前掌握程度  
- 知识点难度  
- 年龄适配（age_range）  
- 知识依赖关系  
""")

st.subheader("推荐学习内容")

with st.container():
    st.success("✅ 推荐知识点：5以内的加法")
    st.caption("难度：★☆☆ | 适龄：4-5岁")

    st.success("✅ 推荐知识点：数量比较")
    st.caption("难度：★☆☆ | 适龄：3-4岁")

st.button("生成新的推荐")
