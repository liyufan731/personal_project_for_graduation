import streamlit as st
import pandas as pd
import numpy as np
from io import BytesIO

# ---------------------------------------
# 页面基础配置
# ---------------------------------------
st.set_page_config(
    page_title="Streamlit 全组件展示模板",
    page_icon="🌟",
    layout="wide",
)

# ---------------------------------------
# Session State 示例
# ---------------------------------------
if "counter" not in st.session_state:
    st.session_state.counter = 0


def increase_counter():
    st.session_state.counter += 1


# ---------------------------------------
# 自定义侧边栏导航
# ---------------------------------------
st.sidebar.title("导航栏")
page = st.sidebar.radio(
    "选择页面",
    ["首页", "文本与输入类组件", "选择器类组件", "媒体展示", "布局与进度反馈", "数据与图表", "上传下载",
     "SessionState 示例"]
)

st.sidebar.markdown("——")
st.sidebar.info("此模板包含绝大部分常用 Streamlit 组件，可直接用于毕设或项目快速搭建。")

# ---------------------------------------
# 页面：首页
# ---------------------------------------
if page == "首页":
    st.title("🌟 Streamlit 全组件精美模板")
    st.markdown("""
    本模板集成了：
    - 文本、输入、按钮等基本组件
    - Selectbox、Slider、多选等交互组件
    - 图片、音频、视频等媒体展示
    - Tabs、Columns、Expander 等布局组件
    - 图表展示（line、bar、area、map）
    - DataFrame 展示
    - 文件上传与下载
    - SessionState
    - 回调函数
    """)
    st.success("请选择左侧导航栏查看完整组件列表。")

# ---------------------------------------
# 页面：文本与输入类组件
# ---------------------------------------
elif page == "文本与输入类组件":
    st.header("文本类组件")
    st.title("标题（H1）")
    st.subheader("副标题（H2）")
    st.markdown("**加粗 Markdown** | *斜体* | 代码：`print('hello')`")
    st.code("for i in range(5): print(i)")

    st.header("输入组件")
    text = st.text_input("文本输入框", placeholder="在此输入文字")
    st.write("你输入了：", text)

    text_area = st.text_area("文本区域", height=120)
    number = st.number_input("数字输入框", min_value=0, max_value=100, step=1)
    date = st.date_input("日期选择")
    time = st.time_input("时间选择")

    st.write("输入结果：", text_area, number, date, time)

# ---------------------------------------
# 页面：选择器类组件
# ---------------------------------------
elif page == "选择器类组件":
    st.header("选择器组件")

    option = st.selectbox("Selectbox 单选", ["A", "B", "C"])
    multi = st.multiselect("Multiselect 多选", ["A", "B", "C"])

    slider = st.slider("滑动条 Slider", 0, 100, 50)
    range_slider = st.slider("范围滑动条", 0, 100, (20, 80))

    radio = st.radio("单选按钮 Radio", ["选项1", "选项2"])
    checkbox = st.checkbox("勾选框 Checkbox")

    st.write(option, multi, slider, range_slider, radio, checkbox)

# ---------------------------------------
# 页面：媒体展示
# ---------------------------------------
elif page == "媒体展示":
    st.header("图片展示")
    st.image("https://picsum.photos/600/300", caption="随机图片示例")

    st.header("视频展示")
    st.video("https://www.w3schools.com/html/mov_bbb.mp4")

    st.header("音频展示")
    st.audio("https://www.w3schools.com/html/horse.mp3")

# ---------------------------------------
# 页面：布局与进度反馈
# ---------------------------------------
elif page == "布局与进度反馈":
    st.header("布局组件")

    st.subheader("Columns 列布局")
    col1, col2, col3 = st.columns(3)
    col1.write("列 1")
    col2.write("列 2")
    col3.write("列 3")

    st.subheader("Tabs 标签页")
    tab1, tab2 = st.tabs(["标签页1", "标签页2"])
    tab1.write("内容 1")
    tab2.write("内容 2")

    st.subheader("Expander 折叠块")
    with st.expander("点击展开"):
        st.write("折叠内容")

    st.header("进度类组件")
    st.progress(70)
    st.spinner("加载中...")

# ---------------------------------------
# 页面：数据与图表
# ---------------------------------------
elif page == "数据与图表":
    st.header("数据展示")
    df = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
    st.dataframe(df)

    st.header("折线图 Line Chart")
    st.line_chart(df)

    st.header("柱状图 Bar Chart")
    st.bar_chart(df)

    st.header("面积图 Area Chart")
    st.area_chart(df)

    st.header("地图 Map（需要经纬度）")
    map_df = pd.DataFrame({
        "lat": np.random.uniform(1.28, 1.30, 20),
        "lon": np.random.uniform(103.80, 103.85, 20)
    })
    st.map(map_df)

# ---------------------------------------
# 页面：上传下载
# ---------------------------------------
elif page == "上传下载":
    st.header("文件上传")
    uploaded_file = st.file_uploader("上传文件")
    if uploaded_file:
        st.write("文件名：", uploaded_file.name)
        st.download_button(
            label="下载上传文件",
            data=uploaded_file.getvalue(),
            file_name=uploaded_file.name,
        )

    st.header("生成 CSV 并下载")
    csv_data = df.to_csv().encode("utf-8")
    st.download_button(
        label="下载示例CSV文件",
        data=csv_data,
        file_name="demo.csv",
        mime="text/csv"
    )

    st.header("生成 Excel 并下载")
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False)
    st.download_button(
        label="下载 Excel 文件",
        data=output.getvalue(),
        file_name="demo.xlsx",
    )

# ---------------------------------------
# 页面：SessionState 示例
# ---------------------------------------
elif page == "SessionState 示例":
    st.header("SessionState 示例")

    st.write("当前计数：", st.session_state.counter)
    st.button("点击 +1", on_click=increase_counter)
