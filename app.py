import streamlit as st
import pandas as pd

from lexer import lexical_analysis
from parser_logic import check_syntax, infix_to_postfix
from evaluator import evaluate_postfix
from tac_generator import generate_tac

st.set_page_config(
    page_title="Arithmetic Expression Evaluator Compiler",
    page_icon="⚙️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #fbf8f3;
    color: #2d1b12;
}

header {
    background: #fbf8f3 !important;
}

.block-container {
    padding-top: 3rem;
    padding-left: 3rem;
    padding-right: 3rem;
    max-width: 1300px;
}

/* DARK COFFEE SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2d1b12, #4b2f1f) !important;
    border-right: 1px solid #6b3f20;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.sidebar-title {
    font-size: 28px;
    font-weight: 900;
    margin-bottom: 30px;
    color: white !important;
}

.sidebar-subtitle {
    font-size: 16px;
    font-weight: 800;
    color: #f3d7b6 !important;
    margin-bottom: 10px;
}

/* SIDEBAR RADIO OPTIONS */
.stRadio div[role="radiogroup"] label {
    padding: 12px 14px;
    border-radius: 12px;
    margin-bottom: 8px;
    color: white !important;
    font-weight: 700 !important;
}

.stRadio div[role="radiogroup"] label:hover {
    background: #6b3f20 !important;
}

.stRadio div[role="radiogroup"] label[data-baseweb="radio"] {
    color: white !important;
}

.stRadio span {
    color: white !important;
}

/* SIDEBAR INPUT */
.stTextInput input {
    background: #fff8ef !important;
    color: #2d1b12 !important;
    border: 1px solid #d8b48a !important;
    border-radius: 10px !important;
    padding: 12px !important;
    font-size: 16px !important;
}

.stTextInput input:focus {
    border: 2px solid #f3d7b6 !important;
    box-shadow: none !important;
}

/* MAIN TEXT */
h1, h2, h3, h4, h5, h6, p, span, label, div {
    color: #2d1b12 !important;
}

.hero {
    text-align: center;
    padding: 35px 20px 30px 20px;
}

.hero h1 {
    font-size: 48px;
    font-weight: 900;
    color: #2d1b12 !important;
    margin-bottom: 18px;
}

.section-line {
    height: 1px;
    background: #d9c3ab;
    margin: 30px 0 40px 0;
}

.section-title {
    font-size: 28px;
    font-weight: 800;
    color: #6b3f20 !important;
    margin-bottom: 25px;
}

.phase-card {
    background: white;
    border: 1px solid #dfcbb4;
    border-radius: 14px;
    padding: 28px 18px;
    min-height: 150px;
    text-align: center;
    box-shadow: 0 10px 24px rgba(80, 47, 25, 0.08);
    transition: all 0.25s ease;
}

.phase-card:hover {
    transform: translateY(-5px);
    background: #fff8ef;
    box-shadow: 0 14px 30px rgba(80, 47, 25, 0.15);
}

.icon-circle {
    width: 68px;
    height: 68px;
    border-radius: 50%;
    background: #f1dfca;
    display: flex;
    justify-content: center;
    align-items: center;
    margin: auto auto 16px auto;
    font-size: 32px;
}

.phase-card-title {
    font-size: 18px;
    font-weight: 800;
    line-height: 1.5;
}

.overview {
    margin-top: 40px;
}

.overview h2 {
    font-size: 28px;
    color: #6b3f20 !important;
}

.overview p {
    font-size: 17px;
    line-height: 1.7;
    color: #3c2a20 !important;
}

.expr-box {
    background: white;
    border: 1px solid #dfcbb4;
    border-left: 7px solid #c89f6a;
    border-radius: 12px;
    padding: 24px;
    font-family: Consolas, monospace;
    font-size: 22px;
    color: #2d1b12 !important;
    margin-top: 20px;
    box-shadow: 0 8px 18px rgba(80, 47, 25, 0.06);
}

.info-card {
    background: white;
    border: 1px solid #dfcbb4;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 10px 24px rgba(80, 47, 25, 0.08);
    margin-bottom: 25px;
}

/* BUTTONS */
.stButton > button {
    background: #d8b48a !important;
    color: #5c3820 !important;
    border: 1px solid #c89f6a !important;
    border-radius: 12px !important;
    padding: 13px 30px !important;
    font-size: 16px !important;
    font-weight: 800 !important;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #c89f6a !important;
    color: white !important;
    border: 1px solid #c89f6a !important;
    transform: translateY(-2px);
}

.stButton > button:focus {
    box-shadow: none !important;
}

/* METRIC */
[data-testid="stMetric"] {
    background: white !important;
    border: 1px solid #dfcbb4 !important;
    border-radius: 14px !important;
    padding: 22px;
}

[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {
    color: #6b3f20 !important;
}

/* TABLE */
.custom-table {
    width: 100%;
    border-collapse: collapse;
    background: white;
    border: 1px solid #dfcbb4;
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 10px 24px rgba(80, 47, 25, 0.08);
}

.custom-table th {
    background: #f4eadc;
    color: #6b3f20 !important;
    padding: 14px;
    text-align: left;
    font-weight: 800;
    border-bottom: 1px solid #dfcbb4;
}

.custom-table td {
    background: white;
    color: #6b3f20 !important;
    padding: 13px;
    border-bottom: 1px solid #ead8c0;
}

.custom-table tr:hover td {
    background: #fff8ef;
}

hr {
    border-color: #dfcbb4 !important;
}
</style>
""", unsafe_allow_html=True)


if "page" not in st.session_state:
    st.session_state.page = 0

pages = [
    "🏠 Home",
    "🔍 Lexical Analysis",
    "✅ Syntax Analysis",
    "🔁 Postfix Conversion",
    "🧮 Expression Evaluation",
    "⚡ Three Address Code"
]

st.sidebar.markdown('<div class="sidebar-title">⚙️ Compiler Menu</div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="sidebar-subtitle">Navigate Phases</div>', unsafe_allow_html=True)

selected = st.sidebar.radio("", pages, index=st.session_state.page)
st.session_state.page = pages.index(selected)

st.sidebar.markdown("---")
st.sidebar.markdown('<div class="sidebar-subtitle">Enter Expression</div>', unsafe_allow_html=True)

expression_input = st.sidebar.text_input(
    "",
    st.session_state.get("expression", "a = 5 + 3 * (2 + 4)")
)

st.session_state.expression = expression_input

st.markdown("""
<div class="hero">
    <h1>⚙️ Arithmetic Expression Evaluator Compiler</h1>
</div>
<div class="section-line"></div>
""", unsafe_allow_html=True)


def expression_box(expr):
    st.markdown(
        f"""
        <div class="expr-box">
            {expr}
        </div>
        """,
        unsafe_allow_html=True
    )


def get_expression_parts():
    expr = st.session_state.expression
    variable = None
    expression = expr

    if "=" in expr:
        variable, expression = expr.split("=", 1)
        variable = variable.strip()
        expression = expression.strip()

    return variable, expression


def custom_table(df):
    html = df.to_html(index=True, escape=False, classes="custom-table")
    st.markdown(html, unsafe_allow_html=True)


def navigation_buttons():
    st.write("")
    st.write("")
    col1, col2, col3 = st.columns([1, 4, 1])

    with col1:
        if st.session_state.page > 0:
            if st.button("⬅ Previous"):
                st.session_state.page -= 1
                st.rerun()

    with col3:
        if st.session_state.page < len(pages) - 1:
            if st.button("Next →"):
                st.session_state.page += 1
                st.rerun()


if st.session_state.page == 0:
    st.markdown('<div class="section-title">📋 Compiler Phases</div>', unsafe_allow_html=True)

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.markdown('<div class="phase-card"><div class="icon-circle">🔍</div><div class="phase-card-title">Lexical<br>Analysis</div></div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="phase-card"><div class="icon-circle">✅</div><div class="phase-card-title">Syntax<br>Analysis</div></div>', unsafe_allow_html=True)

    with c3:
        st.markdown('<div class="phase-card"><div class="icon-circle">🔁</div><div class="phase-card-title">Postfix<br>Conversion</div></div>', unsafe_allow_html=True)

    with c4:
        st.markdown('<div class="phase-card"><div class="icon-circle">🧮</div><div class="phase-card-title">Expression<br>Evaluation</div></div>', unsafe_allow_html=True)

    with c5:
        st.markdown('<div class="phase-card"><div class="icon-circle">⚡</div><div class="phase-card-title">Three Address<br>Code</div></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="overview">
        <h2>📌 Project Overview</h2>
        <p>
        This project demonstrates how a compiler processes an arithmetic expression step by step.
        It covers lexical analysis, syntax checking, postfix conversion, expression evaluation,
        and three address code generation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    expression_box(st.session_state.expression)

    if st.button("▶ Start Compilation"):
        st.session_state.page = 1
        st.rerun()

    navigation_buttons()


elif st.session_state.page == 1:
    st.markdown('<div class="section-title">🔍 Phase 1: Lexical Analysis</div>', unsafe_allow_html=True)

    tokens = lexical_analysis(st.session_state.expression)

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown('<div class="info-card"><b>Input Expression</b></div>', unsafe_allow_html=True)
        expression_box(st.session_state.expression)

    with col2:
        st.metric("Total Tokens", len(tokens))

    df = pd.DataFrame(tokens, columns=["Token", "Token Type"])
    custom_table(df)

    navigation_buttons()


elif st.session_state.page == 2:
    st.markdown('<div class="section-title">✅ Phase 2: Syntax Analysis</div>', unsafe_allow_html=True)

    variable, expression = get_expression_parts()
    tokens = lexical_analysis(expression)

    valid, message = check_syntax(tokens)

    st.markdown('<div class="info-card"><b>Expression Checked</b></div>', unsafe_allow_html=True)
    expression_box(expression)

    if valid:
        st.success(message)
    else:
        st.error(message)

    navigation_buttons()


elif st.session_state.page == 3:
    st.markdown('<div class="section-title">🔁 Phase 3: Infix to Postfix Conversion</div>', unsafe_allow_html=True)

    variable, expression = get_expression_parts()
    tokens = lexical_analysis(expression)
    postfix = infix_to_postfix(tokens)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="info-card"><b>Infix Expression</b></div>', unsafe_allow_html=True)
        expression_box(expression)

    with col2:
        st.markdown('<div class="info-card"><b>Postfix Expression</b></div>', unsafe_allow_html=True)
        expression_box(" ".join(postfix))

    navigation_buttons()


elif st.session_state.page == 4:
    st.markdown('<div class="section-title">🧮 Phase 4: Expression Evaluation</div>', unsafe_allow_html=True)

    variable, expression = get_expression_parts()
    tokens = lexical_analysis(expression)
    postfix = infix_to_postfix(tokens)

    result, steps, message = evaluate_postfix(postfix)

    st.markdown('<div class="info-card"><b>Postfix Expression</b></div>', unsafe_allow_html=True)
    expression_box(" ".join(postfix))

    if result is not None:
        st.success(f"Final Result = {result}")
    else:
        st.warning(message)

    step_data = []
    for i, step in enumerate(steps, start=1):
        step_data.append({
            "Step": i,
            "Operation / Token": step[0],
            "Stack Status": str(step[1])
        })

    if step_data:
        custom_table(pd.DataFrame(step_data))

    navigation_buttons()


elif st.session_state.page == 5:
    st.markdown('<div class="section-title">⚡ Phase 5: Three Address Code Generation</div>', unsafe_allow_html=True)

    variable, expression = get_expression_parts()
    tokens = lexical_analysis(expression)
    postfix = infix_to_postfix(tokens)
    tac = generate_tac(postfix, variable)
    result, steps, message = evaluate_postfix(postfix)

    st.markdown('<div class="info-card"><b>Generated Three Address Code</b></div>', unsafe_allow_html=True)
    expression_box("<br>".join(tac))

    st.markdown('<div class="section-title">📘 Symbol Table</div>', unsafe_allow_html=True)

    if variable:
        value = result if result is not None else "Not Evaluated"
        symbol_df = pd.DataFrame([[variable, value]], columns=["Variable", "Value"])
        custom_table(symbol_df)
    else:
        st.info("No assignment variable found.")

    st.success("Compilation Completed Successfully")

    navigation_buttons()