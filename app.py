import streamlit as st
import pandas as pd
import plotly.express as px
from snownlp import SnowNLP

# 页面基础配置
st.set_page_config(
    page_title="Media Comment Sentiment Analysis Tool",
    layout="wide"
)

# 侧边导航
menu = st.sidebar.selectbox(
    "功能导航",
    ["项目概述", "数据上传与清洗", "评论情感分析", "结果导出"]
)

# ---------------------- 页面1 项目概述 ----------------------
if menu == "项目概述":
    st.title("文娱社交媒体评论情感分析工具")
    st.divider()
    col_left, col_right = st.columns([2,1])
    with col_left:
        st.markdown("""
### 项目背景
在综艺、艺人新媒体宣发工作中，各大社交平台持续产生海量用户评论。
依靠人工逐条筛查舆论倾向耗时久、主观性较强。
本工具通过自然语言处理技术，批量完成中文评论情感识别，统计舆论分布，生成可视化结果，为宣发策略调整提供参考。

### 技术实现
编程语言：Python
文本情感计算：SnowNLP
网页交互界面：Streamlit
数据可视化：Plotly
数据处理：Pandas
        """)
    with col_right:
        st.info("适用场景：短视频评论、微博评论、综艺相关粉丝舆论分析")
        st.success("工作流程：导入原始评论 → 数据清洗 → 情感分析 → 可视化统计 → 导出结果")

# ---------------------- 页面2 数据上传与清洗 ----------------------
elif menu == "数据上传与清洗":
    st.title("数据上传与清洗")
    st.markdown("上传CSV格式的评论原始数据集，自动剔除空白无效数据")
    st.divider()
    raw_file = st.file_uploader("上传csv格式评论数据", type="csv")

    if raw_file:
        import hashlib
        digest = hashlib.sha256(raw_file.getvalue()).hexdigest()
        if digest != st.session_state.get("source_digest"):
            for key in ("clean_data", "final_data", "raw_data"):
                st.session_state.pop(key, None)
            st.session_state["source_digest"] = digest
        try:
            df_raw = pd.read_csv(raw_file, keep_default_na=False)
        except (ValueError, pd.errors.ParserError, pd.errors.EmptyDataError):
            st.error("无法读取文件，请上传带表头的 UTF-8 CSV。")
            st.stop()
        if df_raw.empty:
            st.error("文件中没有评论记录。")
            st.stop()
        st.session_state["raw_data"] = df_raw
        st.subheader("原始数据预览")
        st.dataframe(df_raw)
        st.write(f"原始数据总条数：{df_raw.shape[0]}")

        column = st.selectbox("选择评论文本列", df_raw.columns)
        if st.button("去除空行，生成清洗后数据集"):
            st.session_state.pop("final_data", None)
            st.session_state.pop("clean_data", None)
            df_clean = df_raw.loc[df_raw[column].astype(str).str.strip().ne("")].copy()
            if df_clean.empty:
                st.error("所选列没有有效评论。")
                st.stop()
            st.session_state["text_column"] = column
            st.session_state["clean_data"] = df_clean
            st.success(f"清洗完成！原始{df_raw.shape[0]} 条，有效数据 {df_clean.shape[0]} 条")

# ---------------------- 页面3 评论情感分析 ----------------------
elif menu == "评论情感分析":
    st.title("评论情感分析")
    st.markdown("对清洗后的评论文本进行批量情感打分，区分正向、中性、负向评论")
    st.divider()

    if "clean_data" not in st.session_state:
        st.warning("请先前往【数据上传与清洗】导入并处理数据")
    else:
        df = st.session_state["clean_data"].copy()
        text_column = st.session_state["text_column"]
        st.caption(f"评论文本列：{text_column}")

        def sentiment_analyse(text):
            text_str = str(text)
            nlp_result = SnowNLP(text_str)
            score = nlp_result.sentiments
            if score > 0.6:
                return "正向", score
            elif score < 0.4:
                return "负向", score
            else:
                return "中性", score

        if st.button("开始批量分析"):
            result_list = df[text_column].apply(lambda x: sentiment_analyse(x))
            df["情感倾向"] = [item[0] for item in result_list]
            df["情感分数"] = [item[1] for item in result_list]
            st.session_state["final_data"] = df

            st.success("分析运算结束")
            st.dataframe(df)
            st.divider()
            st.subheader("情感分布统计图表")
            chart = px.pie(df, names="情感倾向", title="评论情感分布统计")
            st.plotly_chart(chart, use_container_width=True)

# ---------------------- 页面4 结果导出 ----------------------
elif menu == "结果导出":
    st.title("分析结果导出")
    st.markdown("下载带有情感标签与分数的完整数据表，用于线下复盘")
    st.divider()
    if "final_data" not in st.session_state:
        st.warning("需要先完成情感分析，生成结果文件")
    else:
        export_df = st.session_state["final_data"]
        st.dataframe(export_df)
        output_csv = export_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "下载csv结果文件",
            data=output_csv,
            file_name="comment_sentiment_result.csv"
        )