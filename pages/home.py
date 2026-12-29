
import streamlit as st

# ==================================================
# HOME DASHBOARD STYLING
# ==================================================

st.markdown("""
<style>

/* Dashboard heading */
.dashboard-title {
    font-size: 2.65rem;
    font-weight: 800;
    color: #173f2e;
    letter-spacing: -1.2px;
    line-height: 1.2;
    margin-bottom: 12px;
}

.dashboard-subtitle {
    font-size: 1.08rem;
    color: #64756b;
    line-height: 1.8;
    margin-bottom: 28px;
}

/* Welcome banner */
.welcome-banner {
    background: linear-gradient(120deg, #e5f2e9, #f4f8f3);
    border: 1px solid #d7e8da;
    border-radius: 15px;
    padding: 25px 28px;
    margin: 25px 0;
}

.welcome-banner h3 {
    color: #173f2e;
    font-size: 1.4rem;
    margin: 0 0 10px 0;
}

.welcome-banner p {
    color: #52675a;
    font-size: 15px;
    line-height: 1.8;
    margin: 0;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #dfe9e1;
    border-radius: 15px;
    padding: 23px 20px;
    min-height: 120px;
    box-shadow: 0 4px 12px rgba(20, 55, 35, 0.05);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 7px 18px rgba(20, 55, 35, 0.09);
}

/* Feature cards */
.feature-card {
    background: #ffffff;
    border: 1px solid #e1eae3;
    border-radius: 14px;
    padding: 22px;
    min-height: 155px;
    margin-bottom: 15px;
    box-shadow: 0 3px 10px rgba(20, 55, 35, 0.04);
}

.feature-icon {
    font-size: 27px;
    margin-bottom: 9px;
}

.feature-title {
    color: #204c37;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 8px;
}

.feature-description {
    color: #64756b;
    font-size: 14px;
    line-height: 1.7;
}

/* Section heading */
.section-heading {
    color: #204c37;
    font-size: 1.55rem;
    font-weight: 750;
    margin: 30px 0 15px 0;
}

/* Project highlights */
.highlight-card {
    background: #f0f6f1;
    border-radius: 12px;
    padding: 17px;
    text-align: center;
    border: 1px solid #dfebe1;
}

.highlight-value {
    color: #173f2e;
    font-size: 22px;
    font-weight: 800;
}

.highlight-label {
    color: #64756b;
    font-size: 13px;
    margin-top: 5px;
}

/* Footer */
.dashboard-footer {
    text-align: center;
    color: #819087;
    font-size: 12px;
    padding: 20px 0 5px 0;
    line-height: 1.7;
}

/* Responsive */
@media (max-width: 768px) {
    .dashboard-title {
        font-size: 2rem;
    }

    .dashboard-subtitle {
        font-size: 0.95rem;
    }

    .welcome-banner {
        padding: 18px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# DASHBOARD HEADER
# ==================================================

st.markdown(
    '<div class="dashboard-title">PlantCare AI Dashboard 🌿</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="dashboard-subtitle">
        Intelligent plant health monitoring powered by deep learning.
        Identify potential plant diseases, explore AI explanations
        and discover useful disease management information.
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# DASHBOARD METRICS
# ==================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🌱 Plant Classes",
        value="15"
    )

with col2:
    st.metric(
        label="🎯 Test Accuracy",
        value="94.61%"
    )

with col3:
    st.metric(
        label="🖼️ Training ",
        value="14,446"
    )

with col4:
    st.metric(
        label="🧪 Test Images",
        value="3,096"
    )


# ==================================================
# WELCOME SECTION
# ==================================================

st.markdown("""
<div class="welcome-banner">
    <h3>Welcome to PlantCare AI</h3>
    <p>
        PlantCare AI is an intelligent plant disease classification
        application powered by a ResNet50 deep learning architecture.
        It analyzes plant leaf images to identify possible diseases
        across 15 classes covering tomato, potato and pepper crops.
        The system combines image classification, Grad-CAM
        explainability and educational disease management information
        in one interactive platform.
    </p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# APPLICATION FEATURES
# ==================================================

st.markdown(
    '<div class="section-heading">Explore Application Features</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🔬</div>
        <div class="feature-title">Disease Detection</div>
        <div class="feature-description">
            Upload a plant leaf image or use your live camera
            to obtain a disease prediction and confidence score.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">AI Explainability</div>
        <div class="feature-description">
            Explore Grad-CAM heatmaps to understand which image
            regions influenced the model's prediction.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Model Performance</div>
        <div class="feature-description">
            Review test accuracy, precision, recall, F1-score
            and comparisons between Custom CNN and ResNet50.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🌱</div>
        <div class="feature-title">Disease Guide</div>
        <div class="feature-description">
            Explore plant disease symptoms, affected crops
            and general management practices.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# MODEL HIGHLIGHTS
# ==================================================

st.markdown(
    '<div class="section-heading">Model Highlights</div>',
    unsafe_allow_html=True
)

h1, h2, h3 = st.columns(3)

with h1:
    st.markdown("""
    <div class="highlight-card">
        <div class="highlight-value">ResNet50</div>
        <div class="highlight-label">Deep Learning Architecture</div>
    </div>
    """, unsafe_allow_html=True)

with h2:
    st.markdown("""
    <div class="highlight-card">
        <div class="highlight-value">224 × 224</div>
        <div class="highlight-label">Model Input Resolution</div>
    </div>
    """, unsafe_allow_html=True)

with h3:
    st.markdown("""
    <div class="highlight-card">
        <div class="highlight-value">Grad-CAM</div>
        <div class="highlight-label">Visual Explainability</div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# PROJECT FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="dashboard-footer">
    <strong>PlantCare AI</strong><br>
    Automated Plant Disease Detection Using Deep Learning<br>
    Computer Vision | Artificial Intelligence | Agriculture
</div>
""", unsafe_allow_html=True)
