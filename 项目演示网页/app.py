import streamlit as st
from core.parser import extract_elements
from core.rule_check import run_rule_check
from core.llm_adapter import llm_analyze
from utils.file_reader import read_docx

st.set_page_config(page_title="民检智鉴", layout="wide")
st.title("⚖️ 民检智鉴 —— 民事检察智能识别模型")
st.markdown("### 丰台区人民检察院课题 | 规则引擎 + 大模型混合增强系统")

uploaded = st.file_uploader("上传裁判文书（.docx）", type="docx")

if uploaded:
    text = read_docx(uploaded)
    info = extract_elements(text)
    rule_clues = run_rule_check(text)
    llm_result = llm_analyze(text)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📌 文书要素解析")
        st.json(info)
    with col2:
        st.subheader("⚠️ 监督线索（规则+大模型融合）")
        final_clues = list(set(rule_clues + llm_result.get("clues", [])))
        for c in final_clues:
            st.warning(c)