
import streamlit as st
import pandas as pd
import plotly.express as px


# ==================================================
# PAGE HEADER
# ==================================================

st.title("📊 Model Performance Dashboard")

st.write(
    "Evaluate and compare the performance of the deep learning "
    "models trained for automated plant disease classification."
)

st.divider()


# ==================================================
# MODEL EVALUATION RESULTS
# ==================================================

# Actual results from project experiments
model_results = pd.DataFrame({
    "Model": ["Custom CNN", "ResNet50"],
    "Accuracy (%)": [70.25, 94.61],
    "Loss": [0.9217, 0.1876],
    "Precision (%)": [73.00, 94.82],
    "Recall (%)": [70.00, 94.61],
    "F1 Score (%)": [69.00, 94.65]
})


# ==================================================
# KEY PERFORMANCE METRICS
# ==================================================

st.subheader("ResNet50 Performance Summary")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Test Accuracy",
        "94.61%"
    )

with col2:
    st.metric(
        "Precision",
        "94.82%"
    )

with col3:
    st.metric(
        "Recall",
        "94.61%"
    )

with col4:
    st.metric(
        "Weighted F1 Score",
        "94.65%"
    )

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Macro F1 Score",
        "94.17%"
    )

with col2:
    st.metric(
        "Test Loss",
        "0.1876"
    )

with col3:
    st.metric(
        "Validation Accuracy",
        "94.70%"
    )


st.divider()


# ==================================================
# MODEL COMPARISON TABLE
# ==================================================

st.subheader("Custom CNN vs ResNet50")

st.write(
    "The following table compares both models using their "
    "recorded test evaluation results."
)

display_results = model_results.copy()

display_results["Loss"] = display_results["Loss"].map(
    lambda value: f"{value:.4f}"
)

for column in [
    "Accuracy (%)",
    "Precision (%)",
    "Recall (%)",
    "F1 Score (%)"
]:
    display_results[column] = display_results[column].map(
        lambda value: f"{value:.2f}%"
    )

st.dataframe(
    display_results,
    use_container_width=True,
    hide_index=True
)


st.divider()


# ==================================================
# ACCURACY COMPARISON
# ==================================================

st.subheader("Model Accuracy Comparison")

accuracy_chart = px.bar(
    model_results,
    x="Model",
    y="Accuracy (%)",
    color="Model",
    text="Accuracy (%)",
    title="Test Accuracy of Deep Learning Models",
    range_y=[0, 100]
)

accuracy_chart.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

accuracy_chart.update_layout(
    showlegend=False,
    yaxis_title="Accuracy (%)",
    xaxis_title="Model",
    plot_bgcolor="white",
    paper_bgcolor="white"
)

st.plotly_chart(
    accuracy_chart,
    use_container_width=True
)


# ==================================================
# LOSS COMPARISON
# ==================================================

st.subheader("Model Loss Comparison")

loss_chart = px.bar(
    model_results,
    x="Model",
    y="Loss",
    color="Model",
    text="Loss",
    title="Test Loss of Deep Learning Models"
)

loss_chart.update_traces(
    texttemplate="%{text:.4f}",
    textposition="outside"
)

loss_chart.update_layout(
    showlegend=False,
    xaxis_title="Model",
    yaxis_title="Test Loss",
    plot_bgcolor="white",
    paper_bgcolor="white"
)

st.plotly_chart(
    loss_chart,
    use_container_width=True
)


st.divider()


# ==================================================
# CLASSIFICATION METRICS COMPARISON
# ==================================================

st.subheader("Classification Metrics Comparison")

metrics_df = model_results.melt(
    id_vars="Model",
    value_vars=[
        "Precision (%)",
        "Recall (%)",
        "F1 Score (%)"
    ],
    var_name="Metric",
    value_name="Score"
)

metrics_chart = px.bar(
    metrics_df,
    x="Metric",
    y="Score",
    color="Model",
    barmode="group",
    text="Score",
    title="Precision, Recall and F1 Score Comparison",
    range_y=[0, 100]
)

metrics_chart.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

metrics_chart.update_layout(
    yaxis_title="Score (%)",
    xaxis_title="Evaluation Metric",
    plot_bgcolor="white",
    paper_bgcolor="white"
)

st.plotly_chart(
    metrics_chart,
    use_container_width=True
)


st.divider()


# ==================================================
# DATASET INFORMATION
# ==================================================

st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Images", "20,638")

with col2:
    st.metric("Training Images", "14,446")

with col3:
    st.metric("Validation Images", "3,096")

with col4:
    st.metric("Testing Images", "3,096")


dataset_df = pd.DataFrame({
    "Dataset Split": [
        "Training",
        "Validation",
        "Testing"
    ],
    "Images": [
        14446,
        3096,
        3096
    ]
})

dataset_chart = px.pie(
    dataset_df,
    names="Dataset Split",
    values="Images",
    hole=0.45,
    title="Dataset Distribution"
)

st.plotly_chart(
    dataset_chart,
    use_container_width=True
)


st.divider()


# ==================================================
# MODEL PERFORMANCE INTERPRETATION
# ==================================================

st.subheader("Performance Analysis")

st.markdown(
    """
    **Custom CNN**

    The baseline Custom CNN achieved 70.25% test accuracy.
    It provides a reference for evaluating the effectiveness
    of transfer learning.

    **ResNet50**

    The ResNet50 transfer learning model achieved 94.61%
    test accuracy and 94.65% weighted F1-score.

    **Overall Comparison**

    ResNet50 outperformed the Custom CNN on the recorded
    test evaluation metrics. Its use of pretrained visual
    features helped improve classification performance.
    """
)

accuracy_improvement = 94.61 - 70.25

st.success(
    f"ResNet50 achieved a {accuracy_improvement:.2f} "
    "percentage-point improvement in test accuracy "
    "over the Custom CNN."
)


# ==================================================
# IMPORTANT EVALUATION NOTE
# ==================================================

st.info(
    "All displayed metrics are based on the recorded project "
    "evaluation results. The confusion matrix and per-class "
    "classification report can be added when their saved "
    "evaluation outputs are available."
)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "PlantCare AI | Model Evaluation | Custom CNN vs ResNet50"
)
