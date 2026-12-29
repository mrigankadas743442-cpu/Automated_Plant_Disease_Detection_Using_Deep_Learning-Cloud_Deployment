
import streamlit as st
import numpy as np
import tensorflow as tf
import cv2
import io

from PIL import Image
from tensorflow.keras.applications.resnet50 import preprocess_input

from utils.prediction import (
    load_model,
    CLASS_NAMES
)


# ==================================================
# PAGE HEADER
# ==================================================

st.title("🧠 AI Explainability - Grad-CAM")

st.write(
    "Understand how the ResNet50 model makes its predictions "
    "using Gradient-weighted Class Activation Mapping (Grad-CAM)."
)

st.divider()


# ==================================================
# LOAD MODEL
# ==================================================

@st.cache_resource(show_spinner=False)
def get_model():
    return load_model()


# ==================================================
# GRAD-CAM FUNCTION
# ==================================================

def generate_gradcam(model, image, class_index=None):

    resized_image = image.convert("RGB").resize((224, 224))

    image_array = np.array(
        resized_image,
        dtype=np.float32
    )

    input_array = preprocess_input(image_array.copy())
    input_array = np.expand_dims(input_array, axis=0)

    # Get nested ResNet50 base model
    base_model = model.get_layer("resnet50")

    # Extract final convolutional feature maps
    feature_extractor = tf.keras.Model(
        inputs=base_model.input,
        outputs=base_model.get_layer(
            "conv5_block3_out"
        ).output
    )

    with tf.GradientTape() as tape:

        feature_maps = feature_extractor(
            input_array,
            training=False
        )

        tape.watch(feature_maps)

        x = feature_maps
        base_found = False

        # Pass feature maps through original classification head
        for layer in model.layers:

            if layer.name == "resnet50":
                base_found = True
                continue

            if base_found:
                x = layer(x, training=False)

        predictions = x

        if class_index is None:
            class_index = int(
                tf.argmax(predictions[0])
            )

        class_score = predictions[:, class_index]

    gradients = tape.gradient(
        class_score,
        feature_maps
    )

    if gradients is None:
        raise ValueError(
            "Unable to calculate Grad-CAM gradients."
        )

    # Global average pooling
    pooled_gradients = tf.reduce_mean(
        gradients,
        axis=(0, 1, 2)
    )

    feature_maps = feature_maps[0]

    # Generate heatmap
    heatmap = tf.reduce_sum(
        feature_maps * pooled_gradients,
        axis=-1
    )

    heatmap = tf.maximum(heatmap, 0)

    heatmap = heatmap / (
        tf.reduce_max(heatmap) +
        tf.keras.backend.epsilon()
    )

    return heatmap.numpy(), predictions.numpy()[0]


# ==================================================
# CREATE HEATMAP OVERLAY
# ==================================================

def create_overlay(image, heatmap, alpha=0.4):

    original = np.array(
        image.convert("RGB").resize((224, 224))
    )

    heatmap_resized = cv2.resize(
        heatmap,
        (224, 224)
    )

    heatmap_uint8 = np.uint8(
        255 * heatmap_resized
    )

    colored_heatmap = cv2.applyColorMap(
        heatmap_uint8,
        cv2.COLORMAP_JET
    )

    colored_heatmap = cv2.cvtColor(
        colored_heatmap,
        cv2.COLOR_BGR2RGB
    )

    overlay = cv2.addWeighted(
        original,
        1 - alpha,
        colored_heatmap,
        alpha,
        0
    )

    return original, colored_heatmap, overlay


# ==================================================
# IMAGE INPUT
# ==================================================

st.subheader("Select Plant Leaf Image")

source = st.radio(
    "Choose image source",
    [
        "Use Previous Prediction Image",
        "Upload New Image"
    ],
    horizontal=True
)

image = None

if source == "Use Previous Prediction Image":

    if "prediction_image" in st.session_state:

        image = st.session_state["prediction_image"]

        st.success(
            "Previous prediction image loaded successfully."
        )

    else:

        st.info(
            "No previous prediction image found. "
            "Upload a new image or visit Disease Detection first."
        )

else:

    uploaded_file = st.file_uploader(
        "Upload leaf image",
        type=["jpg", "jpeg", "png"],
        key="gradcam_upload"
    )

    if uploaded_file is not None:

        try:
            image = Image.open(uploaded_file).convert("RGB")

        except Exception:
            st.error("Unable to open this image.")


# ==================================================
# GRAD-CAM ANALYSIS
# ==================================================

if image is not None:

    st.divider()

    st.subheader("Original Leaf Image")

    st.image(
        image,
        caption="Input Plant Leaf",
        width=400
    )

    if st.button(
        "🧠 Generate Grad-CAM Explanation",
        type="primary",
        use_container_width=True
    ):

        try:

            with st.spinner("Loading ResNet50 model..."):
                model = get_model()

            with st.spinner("Generating Grad-CAM heatmap..."):

                heatmap, predictions = generate_gradcam(
                    model,
                    image
                )

                predicted_index = int(
                    np.argmax(predictions)
                )

                predicted_class = CLASS_NAMES[
                    predicted_index
                ]

                confidence = float(
                    predictions[predicted_index] * 100
                )

                original, colored_heatmap, overlay = (
                    create_overlay(image, heatmap)
                )

                st.session_state["gradcam_result"] = {
                    "heatmap": colored_heatmap,
                    "overlay": overlay,
                    "original": original,
                    "class_name": predicted_class,
                    "confidence": confidence
                }

            st.success("Grad-CAM generated successfully!")

        except Exception as error:

            st.error(
                f"Grad-CAM generation failed: {error}"
            )


# ==================================================
# DISPLAY GRAD-CAM RESULTS
# ==================================================

if "gradcam_result" in st.session_state:

    result = st.session_state["gradcam_result"]

    st.divider()

    st.subheader("Model Prediction")

    col1, col2 = st.columns([1.2, 1])

    # --------------------------------------------------
    # FIXED DISEASE NAME CARD
    # --------------------------------------------------

    with col1:

        with st.container(border=True):

            st.caption("Predicted Disease")

            disease_name = result["class_name"].replace(
                "_", " "
            )

            st.markdown(
                f"**{disease_name}**"
            )

    # --------------------------------------------------
    # CONFIDENCE CARD
    # --------------------------------------------------

    with col2:

        with st.container(border=True):

            st.caption("Prediction Confidence")

            st.markdown(
                f"**{result['confidence']:.2f}%**"
            )

    st.progress(
        max(
            0.0,
            min(1.0, result["confidence"] / 100)
        )
    )

    st.divider()

    # --------------------------------------------------
    # GRAD-CAM VISUALIZATIONS
    # --------------------------------------------------

    st.subheader("Grad-CAM Visualizations")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.image(
            result["original"],
            caption="Original Image",
            use_container_width=True
        )

    with col2:

        st.image(
            result["heatmap"],
            caption="Grad-CAM Heatmap",
            use_container_width=True
        )

    with col3:

        st.image(
            result["overlay"],
            caption="Heatmap Overlay",
            use_container_width=True
        )

    st.divider()

    # --------------------------------------------------
    # HEATMAP INTERPRETATION
    # --------------------------------------------------

    st.subheader("How to Interpret the Heatmap")

    st.markdown(
        """
        - 🔴 **Red / Yellow:** Regions with stronger positive
          influence on the selected prediction.
        - 🔵 **Blue:** Regions with relatively weaker activation.
        - **Overlay:** Combines the original leaf image and
          the Grad-CAM heatmap.

        Grad-CAM indicates model attention, not a confirmed
        biological location of disease.
        """
    )

    # --------------------------------------------------
    # DOWNLOAD GRAD-CAM IMAGE
    # --------------------------------------------------

    heatmap_image = Image.fromarray(
        result["overlay"]
    )

    buffer = io.BytesIO()

    heatmap_image.save(
        buffer,
        format="PNG"
    )

    st.download_button(
        label="📥 Download Grad-CAM Visualization",
        data=buffer.getvalue(),
        file_name="plant_disease_gradcam.png",
        mime="image/png",
        use_container_width=True
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "PlantCare AI | ResNet50 | Gradient-weighted "
    "Class Activation Mapping"
)
