# 文娱社交媒体评论情感分析工具

# Media Comment Sentiment Analysis Tool

## 项目背景 Project Background

我本科就读软件工程专业，平时关注综艺、艺人新媒体宣发领域。社交平台会持续产生大量观众评论，依靠人工逐条判断舆论倾向效率偏低。因此开发这个简易工具，批量完成中文评论情感识别，统计正向、中性、负向舆论分布，生成可视化图表，并支持导出处理后的数据集。

I am an undergraduate student majoring in Software Engineering. I pay attention to new media promotion of variety shows and artists. Massive audience comments are generated on social platforms, and manually judging public opinions is inefficient. This simple tool is developed to conduct batch sentiment analysis on Chinese comments, count positive, neutral and negative opinions, generate visual charts, and export processed datasets.

## 使用技术 Tech Stack

* Python
* Pandas：数据清洗 Data cleaning
* SnowNLP：中文情感计算 Chinese text sentiment analysis
* Streamlit：网页交互界面 Web interactive framework
* Plotly：可视化绘图 Data visualization

## 本地运行指南 How to Run Locally

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
上传 sample_comments.csv，选择「评论内容」列并清洗，运行分析并导出 CSV。10 条样例仅用于演示。

## 项目运行截图
![首页界面](screenshots/home.png)
![数据清洗页面](screenshots/clean.png)
![情感分析页面](screenshots/analysis.png)
![结果导出页面](screenshots/export.png)
