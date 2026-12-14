import streamlit as st

st.set_page_config(page_title="Data Agent Studio", page_icon="✦", layout="wide")

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 10% 0%, rgba(70, 118, 255, .2), transparent 36%),
            radial-gradient(ellipse at 90% 16%, rgba(47, 211, 183, .1), transparent 30%),
            #0a1020;
        color: #eef2ff;
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stAppViewContainer"] .main .block-container { max-width: 1120px; padding: 3rem 2rem 5rem; }
    .hero {
        animation: rise-in .65s cubic-bezier(.2, .75, .25, 1) both;
        background: linear-gradient(135deg, rgba(27, 39, 72, .96), rgba(16, 25, 46, .92));
        border: 1px solid rgba(160, 181, 233, .18);
        border-radius: 26px;
        box-shadow: 0 24px 70px rgba(0, 0, 0, .24);
        margin-bottom: 1.5rem;
        padding: 2rem;
    }
    .eyebrow { color: #75e0c7; font-size: .75rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; }
    .hero h1 { color: #f4f6ff; font-size: clamp(2.4rem, 6vw, 4rem); letter-spacing: -.055em; line-height: 1.04; margin: .8rem 0; }
    .hero p { color: #aeb9d6; margin: 0; }
    [data-testid="stVerticalBlockBorderWrapper"] {
        animation: rise-in .55s .12s both;
        background: rgba(17, 27, 49, .84);
        border: 1px solid rgba(160, 181, 233, .15);
        border-radius: 20px;
        padding: 1.35rem;
        transition: border-color .2s ease, transform .2s ease;
    }
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(117, 224, 199, .44);
        transform: translateY(-2px);
    }
    .metric { color: #75e0c7; font-size: 1.5rem; font-weight: 700; }
    @keyframes rise-in { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: .01ms !important;
        }
    }
    </style>
    <div class="hero">
        <div class="eyebrow">Agent workspace · SQL and data workflows</div>
        <h1>Make data work<br>feel effortless.</h1>
        <p>A clear control surface for preparing and reviewing data-agent tasks.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

metrics = st.columns(3)
for column, value, label in zip(metrics, ["Ready", "Preview", "Manual"], ["Workspace", "SQL review", "Deployment"]):
    with column:
        with st.container(border=True):
            st.markdown(f'<div class="metric">{value}</div><div>{label}</div>', unsafe_allow_html=True)

st.write("")
left, right = st.columns([1, 1], gap="large")
with left:
    with st.container(border=True):
        st.subheader("Describe a data task")
        st.text_area("Task brief", placeholder="Describe the source data and the transformation you need.", height=150)
        st.selectbox("Target database", ["Choose a database", "PostgreSQL", "Other"])
        st.button("Prepare SQL preview", disabled=True, use_container_width=True)

with right:
    with st.container(border=True):
        st.subheader("SQL review")
        st.code("-- SQL preview will appear here after the agent backend is connected.", language="sql")
        st.caption("Review first; database execution is not available in this UI preview.")

st.info("Front-end preview only · No SQL is generated or executed from this screen.")
