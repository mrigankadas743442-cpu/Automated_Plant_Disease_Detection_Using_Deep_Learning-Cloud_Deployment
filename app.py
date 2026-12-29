
import streamlit as st
import textwrap

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PlantCare AI | Plant Disease Detection",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #f7f9f7;
    color: #24352c;
    font-family: "Inter", "Segoe UI", Arial, sans-serif;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Main typography */
h1 {
    color: #173f2e !important;
    font-size: 2.3rem !important;
    font-weight: 750 !important;
    letter-spacing: -0.6px;
    line-height: 1.3;
}

h2 {
    color: #204c37 !important;
    font-size: 1.65rem !important;
    font-weight: 700 !important;
}

h3 {
    color: #285b40 !important;
    font-size: 1.25rem !important;
    font-weight: 650 !important;
}

p {
    color: #46564d;
    font-size: 15px;
    line-height: 1.75;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102d24;
    min-width: 260px;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #ffffff;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    color: #ffffff;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {
    color: #b9d5c5 !important;
}

[data-testid="stSidebar"] [data-testid="stNavLink"],
[data-testid="stSidebar"] [data-testid="stNavLink"] span {
    color: #ffffff !important;
}

[data-testid="stSidebar"] hr {
    border-color: #315347 !important;
}

/* Sidebar branding */
.brand-title {
    font-size: 27px;
    font-weight: 800;
    color: #ffffff !important;
    margin-bottom: 0;
    letter-spacing: -0.5px;
}

.brand-subtitle {
    font-size: 12px;
    color: #b9d5c5 !important;
    margin-top: 3px;
    line-height: 1.5;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #ffffff;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e2eae4;
    min-width: 0 !important;
    height: auto !important;
    box-shadow: 0 2px 8px rgba(20, 55, 35, 0.04);
}

[data-testid="stMetricValue"] {
    overflow: visible !important;
    white-space: normal !important;
}

[data-testid="stMetricValue"] > div {
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    overflow-wrap: anywhere !important;
    word-break: normal !important;
    font-size: clamp(1.25rem, 2vw, 2rem) !important;
    font-weight: 700 !important;
    color: #173f2e !important;
    line-height: 1.3 !important;
}

[data-testid="stMetricLabel"] {
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    color: #718078 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton > button {
    border-radius: 8px;
    font-weight: 600;
    min-height: 42px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #2d7650;
    color: #1d6840;
}

/* Tables and expanders */
[data-testid="stTable"] {
    width: 100%;
}

[data-testid="stExpander"] {
    border-radius: 10px;
    border: 1px solid #e2eae4;
}

/* General text wrapping */
h1, h2, h3, p {
    overflow-wrap: anywhere;
    word-break: normal;
}

/* Responsive design */
@media (max-width: 768px) {
    .main .block-container {
        padding: 1.2rem 1rem;
    }

    h1 {
        font-size: 1.8rem !important;
    }

    h2 {
        font-size: 1.4rem !important;
    }

    [data-testid="stMetricValue"] > div {
        font-size: 1.25rem !important;
    }

    [data-testid="stSidebar"] {
        min-width: 0;
    }
}

/* Hide Streamlit footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# SIDEBAR BRANDING
# ==================================================

with st.sidebar:

    # Brand logo and title
    st.markdown(
        textwrap.dedent("""
<div style="padding: 15px 5px 25px 5px;">
    <div style="font-size:42px;">🌿</div>
    <div class="brand-title">PlantCare AI</div>
    <div class="brand-subtitle">
        Intelligent Plant Health Assistant
    </div>
</div>
        """),
        unsafe_allow_html=True
    )

    st.divider()

    # AI model information
    st.caption("AI POWERED BY")
    st.markdown("**ResNet50 Deep Learning Model**")

    st.divider()

    # Project information
    st.markdown(
        textwrap.dedent("""
<div style="font-size:12px; color:#b9d5c5;
            font-weight:700; letter-spacing:1px;">
    PROJECT
</div>
<div style="font-size:13px; color:#ffffff; line-height:1.7;">
    Automated Plant Disease Detection
</div>
<br>
<div style="font-size:11px; color:#b9d5c5;">
    COMPUTER VISION | AGRICULTURE AI
</div>
        """),
        unsafe_allow_html=True
    )

    st.divider()

    # Model specifications
    st.caption("MODEL INFORMATION")

    st.markdown("""
**Architecture:** ResNet50

**Input Size:** 224 × 224

**Classification:** 15 Classes

**Test Accuracy:** 94.61%
    """)

    st.divider()

    # Sidebar footer
    st.markdown(
        textwrap.dedent("""
<div style="text-align:center; color:#b9d5c5;
            font-size:11px; padding:10px 0;">
    PlantCare AI<br>
    Deep Learning Project
</div>
        """),
        unsafe_allow_html=True
    )

# ==================================================
# MULTI-PAGE NAVIGATION
# ==================================================

pages = {
    "Workspace": [
        st.Page(
            "pages/home.py",
            title="Home",
            icon="🏠",
            default=True
        ),
        st.Page(
            "pages/disease_detection.py",
            title="Disease Detection",
            icon="🔬"
        ),
        st.Page(
            "pages/ai_explainability.py",
            title="AI Explainability",
            icon="🧠"
        )
    ],

    "Insights": [
        st.Page(
            "pages/model_performance.py",
            title="Model Performance",
            icon="📊"
        ),
        st.Page(
            "pages/disease_guide.py",
            title="Disease Guide",
            icon="🌱"
        ),
        st.Page(
            "pages/about_project.py",
            title="About Project",
            icon="ℹ️"
        )
    ]
}

# ==================================================
# NAVIGATION INITIALIZATION
# ==================================================

navigation = st.navigation(
    pages,
    position="sidebar"
)

navigation.run()
