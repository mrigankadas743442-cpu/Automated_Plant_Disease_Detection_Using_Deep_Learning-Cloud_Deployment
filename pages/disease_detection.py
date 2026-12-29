
import streamlit as st
import pandas as pd

from PIL import Image
from utils.prediction import load_model, predict_disease, CLASS_NAMES


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.title("🔬 Plant Disease Detection")

st.write(
    "Identify possible plant diseases using our ResNet50 "
    "deep learning model. Upload an image or capture a leaf "
    "using your live camera."
)

st.divider()


# ==================================================
# DISEASE MANAGEMENT RECOMMENDATIONS
# ==================================================

RECOMMENDATIONS = {
    "Pepper__bell___Bacterial_spot": [
        "Remove severely affected leaves.",
        "Avoid overhead irrigation and prolonged leaf wetness.",
        "Disinfect gardening tools.",
        "Seek local agricultural advice for suitable management."
    ],

    "Pepper__bell___healthy": [
        "Continue regular plant monitoring.",
        "Maintain balanced watering and nutrition.",
        "Inspect leaves regularly for early symptoms."
    ],

    "Potato___Early_blight": [
        "Remove infected plant debris.",
        "Avoid wetting foliage during irrigation.",
        "Maintain proper spacing and airflow.",
        "Consult an agricultural expert about fungicide options."
    ],

    "Potato___Late_blight": [
        "Inspect nearby plants for similar symptoms.",
        "Remove severely affected plant material safely.",
        "Avoid overhead watering.",
        "Seek prompt local agricultural advice."
    ],

    "Potato___healthy": [
        "Continue regular crop monitoring.",
        "Maintain appropriate soil moisture.",
        "Use healthy planting material."
    ],

    "Tomato_Bacterial_spot": [
        "Remove severely affected leaves.",
        "Avoid handling plants when foliage is wet.",
        "Disinfect gardening tools.",
        "Improve airflow between plants."
    ],

    "Tomato_Early_blight": [
        "Remove infected lower leaves.",
        "Keep foliage dry during irrigation.",
        "Remove infected crop debris.",
        "Consult local experts about disease management."
    ],

    "Tomato_Late_blight": [
        "Inspect the entire crop for spreading symptoms.",
        "Remove severely affected plant material safely.",
        "Avoid overhead irrigation.",
        "Seek prompt agricultural advice."
    ],

    "Tomato_Leaf_Mold": [
        "Improve ventilation around plants.",
        "Reduce excessive humidity.",
        "Avoid wetting leaves during watering.",
        "Remove heavily affected leaves."
    ],

    "Tomato_Septoria_leaf_spot": [
        "Remove infected lower leaves.",
        "Avoid overhead irrigation.",
        "Remove crop debris after harvest.",
        "Maintain adequate spacing between plants."
    ],

    "Tomato_Spider_mites_Two_spotted_spider_mite": [
        "Inspect the underside of leaves for mites and webbing.",
        "Remove heavily infested leaves.",
        "Monitor nearby plants for infestation.",
        "Seek local advice about integrated pest management."
    ],

    "Tomato__Target_Spot": [
        "Remove severely affected leaves.",
        "Improve air circulation.",
        "Avoid prolonged leaf wetness.",
        "Remove infected crop residues."
    ],

    "Tomato__Tomato_YellowLeaf__Curl_Virus": [
        "Inspect plants for whiteflies.",
        "Remove severely affected plants according to local guidance.",
        "Control weeds around the crop.",
        "Use healthy seedlings and monitor nearby plants."
    ],

    "Tomato__Tomato_mosaic_virus": [
        "Remove severely affected plants according to local guidance.",
        "Disinfect tools after handling infected plants.",
        "Avoid handling healthy plants after infected plants.",
        "Use certified healthy seeds and seedlings."
    ],

    "Tomato_healthy": [
        "Continue regular plant monitoring.",
        "Maintain balanced watering and nutrition.",
        "Inspect plants regularly for early symptoms."
    ]
}


# ==================================================
# LOAD TRAINED RESNET50 MODEL
# ==================================================

@st.cache_resource
def get_model():
    return load_model()


try:
    model = get_model()

except Exception as error:
    st.error(f"Unable to load ResNet50 model: {error}")
    st.stop()


# ==================================================
# IMAGE INPUT METHOD
# ==================================================

st.subheader("Choose Image Input Method")

input_method = st.radio(
    "Select how you want to provide the plant leaf image:",
    ["Upload Image", "Live Camera"],
    horizontal=True
)

uploaded_file = None


# ==================================================
# IMAGE UPLOAD
# ==================================================

if input_method == "Upload Image":

    st.markdown("### 📁 Upload Plant Leaf Image")

    uploaded_file = st.file_uploader(
        "Choose a JPG, JPEG or PNG image",
        type=["jpg", "jpeg", "png"],
        help="Upload a clear image of a single plant leaf."
    )


# ==================================================
# LIVE CAMERA CAPTURE
# ==================================================

elif input_method == "Live Camera":

    st.markdown("### 📷 Capture Plant Leaf Image")

    st.info(
        "Allow camera permission in your browser. "
        "Position the leaf clearly and capture the image."
    )

    uploaded_file = st.camera_input(
        "Capture Plant Leaf"
    )


# ==================================================
# PROCESS IMAGE
# ==================================================

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file).convert("RGB")

    except Exception:
        st.error(
            "Invalid image. Please upload or capture another image."
        )
        st.stop()

    image_width, image_height = image.size
    file_size = uploaded_file.size / 1024

    st.divider()

    # --------------------------------------------------
    # IMAGE PREVIEW
    # --------------------------------------------------

    st.subheader("Image Preview")

    col1, col2 = st.columns([1.1, 1])

    with col1:
        st.image(
            image,
            caption="Selected Plant Leaf Image",
            use_container_width=True
        )

    with col2:
        st.markdown("### Image Information")

        st.write(f"**Input Method:** {input_method}")
        st.write(f"**Image Width:** {image_width} pixels")
        st.write(f"**Image Height:** {image_height} pixels")
        st.write(f"**File Size:** {file_size:.2f} KB")
        st.write("**Image Format:** RGB")
        st.write("**Model Input Size:** 224 × 224")

        st.info(
            "The image will be resized and processed "
            "using the ResNet50 preprocessing function."
        )

    st.divider()

    # --------------------------------------------------
    # PREDICTION BUTTON
    # --------------------------------------------------

    st.subheader("AI Disease Analysis")

    if st.button(
        "🔍 Analyze Leaf Image",
        type="primary",
        use_container_width=True
    ):

        try:
            with st.spinner(
                "ResNet50 is analyzing the plant leaf image..."
            ):
                result = predict_disease(model, image)

            st.session_state["prediction_result"] = result
            st.session_state["prediction_image"] = image
            st.session_state["prediction_input_method"] = input_method

            st.success("Image analysis completed successfully!")

        except Exception as error:
            st.error(f"Prediction failed: {error}")
            st.stop()


# ==================================================
# DISPLAY PREDICTION RESULTS
# ==================================================

result = st.session_state.get("prediction_result")

if result is not None:

    try:
        # Extract prediction values
        predicted_class = result["class_name"]
        confidence = float(result["confidence"])
        probabilities = result["all_probabilities"]

        # Convert confidence to percentage
        confidence_percent = (
            confidence * 100 if confidence <= 1 else confidence
        )

        # Convert probabilities to numeric values
        probabilities = [
            float(value) for value in probabilities
        ]

        # Normalize probabilities if provided as percentages
        if probabilities and max(probabilities) > 1:
            probabilities = [
                value / 100 for value in probabilities
            ]

        # Validate number of classes
        if len(probabilities) != len(CLASS_NAMES):
            raise ValueError(
                "The number of prediction probabilities does not "
                "match the 15 model classes."
            )

        predicted_disease = predicted_class.replace("_", " ")

    except (KeyError, TypeError, ValueError) as error:
        st.error(f"Unable to process prediction results: {error}")
        st.stop()

    st.divider()

    # --------------------------------------------------
    # PREDICTION RESULTS - FIXED DISPLAY
    # --------------------------------------------------

    st.subheader("Prediction Results")

    result_col1, result_col2 = st.columns([1.2, 1])

    with result_col1:
        with st.container(border=True):

            st.caption("Predicted Disease")

            st.markdown(
                f"**{predicted_disease}**"
            )

    with result_col2:
        with st.container(border=True):

            st.caption("Prediction Confidence")

            st.markdown(
                f"**{confidence_percent:.2f}%**"
            )

    st.progress(
        max(0.0, min(1.0, confidence_percent / 100))
    )

    # --------------------------------------------------
    # CONFIDENCE INTERPRETATION
    # --------------------------------------------------

    if confidence_percent >= 80:

        st.success(
            "High model confidence. The prediction is "
            "strongly favored among the 15 trained classes."
        )

    elif confidence_percent >= 60:

        st.warning(
            "Moderate model confidence. Verify the result "
            "with visual inspection or an agricultural expert."
        )

    else:

        st.warning(
            "Low model confidence. Try a clearer image with "
            "better lighting and a visible leaf surface."
        )

    st.caption(
        "Confidence is the model's predicted class probability, "
        "not a guarantee of diagnostic accuracy."
    )

    # --------------------------------------------------
    # TOP THREE PREDICTIONS
    # --------------------------------------------------

    st.divider()

    st.subheader("Top Three Predictions")

    top_indices = sorted(
        range(len(probabilities)),
        key=lambda index: probabilities[index],
        reverse=True
    )[:3]

    top_data = pd.DataFrame({
        "Disease Class": [
            CLASS_NAMES[index].replace("_", " ")
            for index in top_indices
        ],

        "Confidence (%)": [
            round(probabilities[index] * 100, 2)
            for index in top_indices
        ]
    })

    st.dataframe(
        top_data,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # DISEASE MANAGEMENT RECOMMENDATIONS
    # --------------------------------------------------

    st.divider()

    st.subheader("🌱 Disease Management Recommendations")

    recommendations = RECOMMENDATIONS.get(
        predicted_class,
        ["Consult a qualified agricultural expert."]
    )

    if predicted_class.endswith("healthy"):

        st.success("The model predicts a healthy leaf.")

    else:

        st.warning(
            "The model predicts a possible disease or pest condition."
        )

    for recommendation in recommendations:
        st.markdown(f"- {recommendation}")

    st.caption(
        "These are general educational suggestions, not a "
        "confirmed field diagnosis or pesticide prescription. "
        "Consult a qualified agricultural expert before treatment."
    )

    # --------------------------------------------------
    # ALL 15 CLASS PROBABILITIES
    # --------------------------------------------------

    st.divider()

    st.subheader("All Class Probabilities")

    probability_df = pd.DataFrame({
        "Disease": [
            name.replace("_", " ")
            for name in CLASS_NAMES
        ],

        "Probability (%)": [
            round(probability * 100, 2)
            for probability in probabilities
        ]
    })

    probability_df = probability_df.sort_values(
        by="Probability (%)",
        ascending=False
    )

    st.bar_chart(
        probability_df.set_index("Disease"),
        horizontal=True
    )

    # --------------------------------------------------
    # DOWNLOAD PREDICTION REPORT
    # --------------------------------------------------

    st.divider()

    st.subheader("Download Prediction Report")

    report = f"""
PLANTCARE AI - DISEASE DETECTION REPORT

Input Method: {st.session_state.get("prediction_input_method", "Unknown")}

Predicted Class: {predicted_disease}

Prediction Confidence: {confidence_percent:.2f}%

Model: ResNet50

Number of Classes: 15

TOP THREE PREDICTIONS

{top_data.to_string(index=False)}

MANAGEMENT RECOMMENDATIONS

{chr(10).join("- " + item for item in recommendations)}

NOTE:
This is an AI-generated educational prediction.
It is not a confirmed agricultural diagnosis.
Consult a qualified agricultural expert.
"""

    st.download_button(
        label="📥 Download Prediction Report",
        data=report,
        file_name="plant_disease_prediction_report.txt",
        mime="text/plain",
        use_container_width=True
    )

else:

    st.info(
        "Choose Upload Image or Live Camera to provide "
        "a plant leaf image and begin analysis."
    )


# ==================================================
# PAGE FOOTER
# ==================================================

st.divider()

st.caption(
    "PlantCare AI | ResNet50 Deep Learning | "
    "Automated Plant Disease Detection"
)
