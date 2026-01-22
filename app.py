import streamlit as st
import sqlite3
import pandas as pd

# 设置页面配置
st.set_page_config(page_title="Medi-Board AI", page_icon="🏥", layout="wide")

# 标题和简介
st.title("🏥 Medi-Board AI 医疗专家智库")
st.markdown("""
> **离线医疗知识检索系统** | 数据源：360,000+ 条正高考试题库  
> *Red Team Ops / Offline Usage*
""")

# 连接数据库函数
@st.cache_resource
def get_connection():
    return sqlite3.connect("medical_exam.db", check_same_thread=False)

conn = get_connection()
cursor = conn.cursor()

# 侧边栏
with st.sidebar:
    st.header("🔍 检索设置")
    limit = st.slider("显示结果数量", 1, 10, 3)
    st.info("本系统运行于本地 SQLite 环境，无网络依赖。")

# 主搜索框
query = st.text_input("请输入医疗关键词 (例如：脑卒中, 高血压, 糖尿病)", "")

if query:
    st.subheader(f"关于 '{query}' 的检索结果：")
    
    # 执行 SQL 查询
    sql = "SELECT content, options, answer, analysis FROM question_bank WHERE content LIKE ? LIMIT ?"
    cursor.execute(sql, (f'%{query}%', limit))
    results = cursor.fetchall()

    if not results:
        st.warning("未找到相关内容，请尝试更换关键词。")
    else:
        for i, row in enumerate(results):
            content, options, answer, analysis = row
            
            # 使用卡片样式展示
            with st.expander(f"📄 证据 #{i+1}: {content[:30]}...", expanded=True):
                st.markdown(f"**题目内容:** \n{content}")
                st.code(f"{options}", language="text")
                
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.success(f"✅ 专家答案: **{answer}**")
                with col2:
                    if analysis:
                        st.info(f"💡 **深度解析:** \n{analysis}")
                    else:
                        st.caption("暂无解析")

# 页脚
st.divider()
st.caption("🔒 Created for AI & Cybersecurity Portfolio by j32ryc")
