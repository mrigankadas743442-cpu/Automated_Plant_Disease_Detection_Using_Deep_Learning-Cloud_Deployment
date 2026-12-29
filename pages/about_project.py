
import streamlit as st

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.title("ℹ️ About PlantCare AI")

st.write(
    "An intelligent plant disease detection and analysis "
    "system powered by deep learning and computer vision."
)

st.divider()


# ==================================================
# PROJECT OVERVIEW
# ==================================================

st.header("Project Overview")

st.markdown(
    """
    **PlantCare AI** is an automated plant disease detection
    application developed using deep learning and computer vision.

    The system uses a ResNet50 transfer learning model to
    classify plant leaf images into 15 disease and healthy
    categories covering Pepper, Potato and Tomato crops.

    The application provides image upload, live camera input,
    disease prediction, confidence scores, class probabilities,
    Grad-CAM visual explanations and general disease management
    recommendations.
    """
)

st.divider()


# ==================================================
# KEY PROJECT STATISTICS
# ==================================================

st.header("Project at a Glance")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Plant Classes", "15")

with col2:
    st.metric("Dataset Images", "20,638")

with col3:
    st.metric("Test Accuracy", "94.61%")

with col4:
    st.metric("Crop Groups", "3")

st.divider()


# ==================================================
# PROJECT OBJECTIVES
# ==================================================

st.header("Project Objectives")

objectives = [
    "Develop an automated plant disease classification system.",
    "Build a Custom CNN baseline model.",
    "Apply ResNet50 transfer learning for improved classification.",
    "Classify 15 plant disease and healthy categories.",
    "Generate visual explanations using Grad-CAM.",
    "Create a professional multi-page Streamlit application.",
    "Provide preliminary disease management information."
]

for objective in objectives:
    st.markdown(f"- {objective}")

st.divider()


# ==================================================
# DATASET DESCRIPTION
# ==================================================

st.header("Dataset Description")

st.write(
    """
    The dataset contains 20,638 plant leaf images distributed
    across 15 classes belonging to three crop groups.
    Images were resized to 224 × 224 pixels for model training.
    """
)

dataset_df = {
    "Dataset Split": ["Training", "Validation", "Testing"],
    "Number of Images": [14446, 3096, 3096],
    "Percentage": ["70%", "15%", "15%"]
}

st.table(dataset_df)

st.subheader("Supported Crops")

crop_col1, crop_col2, crop_col3 = st.columns(3)

with crop_col1:
    st.markdown("### 🌶️ Pepper")
    st.caption("Bell Pepper")

with crop_col2:
    st.markdown("### 🥔 Potato")
    st.caption("Potato")

with crop_col3:
    st.markdown("### 🍅 Tomato")
    st.caption("Tomato")

st.divider()


# ==================================================
# METHODOLOGY
# ==================================================

st.header("Project Methodology")

st.markdown(
    """
    **Data Preparation**

    - Dataset loading and inspection.
    - Image resizing to 224 × 224.
    - Training, validation and testing split.
    - ResNet50 image preprocessing.

    **Model Development**

    - Custom CNN baseline architecture.
    - ResNet50 transfer learning.
    - Model evaluation using classification metrics.
    - Grad-CAM explainability.

    **Application Development**

    - Streamlit multi-page interface.
    - Image upload and live camera input.
    - Disease prediction and confidence display.
    - Disease knowledge and management guide.
    """
)

st.divider()


# ==================================================
# MODEL ARCHITECTURE
# ==================================================

st.header("Deep Learning Architecture")

with st.expander("Custom CNN Model"):

    st.markdown(
        """
        The Custom CNN baseline contains four convolutional
        blocks with 32, 64, 128 and 256 filters.

        The architecture uses batch normalization, max pooling,
        global average pooling, a dense layer and dropout before
        the final 15-class softmax output.
        """
    )

    st.metric("Custom CNN Test Accuracy", "70.25%")


with st.expander("ResNet50 Transfer Learning Model"):

    st.markdown(
        """
        ResNet50 is used as the main transfer learning model.
        Its pretrained convolutional layers extract image
        features, while a custom classification head predicts
        one of the 15 plant categories.
        """
    )

    st.metric("ResNet50 Test Accuracy", "94.61%")


st.divider()


# ==================================================
# MODEL EVALUATION
# ==================================================

st.header("Model Evaluation Results")

comparison = {
    "Evaluation Metric": [
        "Test Accuracy",
        "Test Loss",
        "Weighted Precision",
        "Weighted Recall",
        "Weighted F1 Score",
        "Macro F1 Score",
        "Validation Accuracy"
    ],
    "Custom CNN": [
        "70.25%",
        "0.9217",
        "73.00% (approx.)",
        "70.00% (approx.)",
        "69.00% (approx.)",
        "Not available",
        "Not displayed"
    ],
    "ResNet50": [
        "94.61%",
        "0.1876",
        "94.82%",
        "94.61%",
        "94.65%",
        "94.17%",
        "94.70%"
    ]
}

st.table(comparison)

st.success(
    "ResNet50 achieved a 24.36 percentage-point improvement "
    "in test accuracy over the Custom CNN baseline."
)

st.caption(
    "Custom CNN precision, recall and F1 values are approximate "
    "recorded results. ResNet50 metrics are based on the final "
    "test evaluation."
)

st.divider()


# ==================================================
# APPLICATION FEATURES
# ==================================================

st.header("Application Features")

features = [
    (
        "📷 Image Upload",
        "Upload JPG, JPEG or PNG plant leaf images."
    ),
    (
        "🎥 Live Camera",
        "Capture plant leaf images through the camera."
    ),
    (
        "🔬 Disease Prediction",
        "Predict one of the 15 trained plant categories."
    ),
    (
        "📊 Confidence Analysis",
        "View prediction confidence and class probabilities."
    ),
    (
        "🧠 Grad-CAM Explainability",
        "Visualize image regions that influence the model prediction."
    ),
    (
        "📈 Model Performance",
        "Compare Custom CNN and ResNet50 evaluation results."
    ),
    (
        "🌱 Disease Knowledge Centre",
        "Explore crop-specific symptoms and general management."
    ),
    (
        "📥 Prediction Reports",
        "Download prediction reports and Grad-CAM visualizations."
    )
]

for feature, description in features:

    with st.container(border=True):
        st.markdown(f"**{feature}**")
        st.write(description)


st.divider()


# ==================================================
# TECHNOLOGY STACK
# ==================================================

st.header("Technology Stack")

technologies = {
    "Programming Language": "Python",
    "Deep Learning Framework": "TensorFlow / Keras",
    "Computer Vision": "OpenCV",
    "Image Processing": "Pillow, NumPy",
    "Data Visualization": "Plotly, Matplotlib",
    "Web Application": "Streamlit",
    "Development Environment": "Google Colab and VS Code",
    "Deployment Target": "Streamlit Community Cloud"
}

for technology, tool in technologies.items():
    st.markdown(f"**{technology}:** {tool}")


st.divider()


# ==================================================
# PROJECT LIMITATIONS
# ==================================================

st.header("Limitations and Considerations")

st.markdown(
    """
    - The model is trained on a defined set of 15 classes.
    - Unseen crops and disease categories may not be identified correctly.
    - Image quality, lighting and background can influence predictions.
    - Similar symptoms may occur across different plant diseases.
    - Prediction confidence is not a guarantee of diagnostic accuracy.
    - Grad-CAM indicates model activation, not biological causation.
    """
)

st.warning(
    "PlantCare AI is an educational decision-support prototype. "
    "Predictions should not replace laboratory testing or advice "
    "from qualified agricultural experts."
)


st.divider()


# ==================================================
# PROJECT SUMMARY
# ==================================================

st.header("Project Summary")

st.markdown(
    """
    PlantCare AI demonstrates the application of deep learning
    and computer vision to preliminary plant disease identification.

    By combining ResNet50 classification, Grad-CAM explainability
    and an interactive Streamlit interface, the project provides
    an integrated platform for plant leaf analysis and educational
    disease information.
    """
)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "PlantCare AI | Automated Plant Disease Detection "
    "| Deep Learning Project"
)
