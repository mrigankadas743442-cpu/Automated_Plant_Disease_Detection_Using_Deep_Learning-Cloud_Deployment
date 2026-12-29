
import streamlit as st

# ==================================================
# PAGE HEADER
# ==================================================

st.title("🌱 Plant Disease Knowledge Centre")

st.write(
    "Explore common plant diseases and learn about their "
    "symptoms, affected crops, and general management practices."
)

st.divider()


# ==================================================
# DISEASE DATABASE
# ==================================================

DISEASES = {
    "Pepper__bell___Bacterial_spot": {
        "crop": "Bell Pepper",
        "type": "Bacterial Disease",
        "symptoms": [
            "Small water-soaked spots on leaves.",
            "Dark brown or black lesions.",
            "Yellowing around affected areas.",
            "Leaf drop in severe infections."
        ],
        "management": [
            "Remove severely infected leaves.",
            "Avoid overhead irrigation.",
            "Disinfect gardening tools.",
            "Use healthy seeds and seedlings.",
            "Consult local agricultural experts."
        ]
    },

    "Pepper__bell___healthy": {
        "crop": "Bell Pepper",
        "type": "Healthy",
        "symptoms": [
            "Green and normally developed leaves.",
            "No visible disease lesions.",
            "Normal leaf structure."
        ],
        "management": [
            "Maintain balanced irrigation.",
            "Provide appropriate nutrients.",
            "Monitor plants regularly.",
            "Maintain good growing conditions."
        ]
    },

    "Potato___Early_blight": {
        "crop": "Potato",
        "type": "Fungal Disease",
        "symptoms": [
            "Brown spots on older leaves.",
            "Concentric ring patterns resembling a target.",
            "Yellowing around lesions.",
            "Premature leaf drying."
        ],
        "management": [
            "Remove infected plant debris.",
            "Maintain adequate plant spacing.",
            "Avoid overhead watering.",
            "Use crop rotation.",
            "Consult an agricultural expert about suitable fungicides."
        ]
    },

    "Potato___Late_blight": {
        "crop": "Potato",
        "type": "Oomycete Disease",
        "symptoms": [
            "Dark irregular lesions on leaves.",
            "Water-soaked areas.",
            "White growth may appear under humid conditions.",
            "Rapid leaf deterioration."
        ],
        "management": [
            "Inspect crops frequently.",
            "Remove severely infected material safely.",
            "Avoid prolonged leaf wetness.",
            "Use healthy planting material.",
            "Seek prompt agricultural advice."
        ]
    },

    "Potato___healthy": {
        "crop": "Potato",
        "type": "Healthy",
        "symptoms": [
            "Green leaves.",
            "Normal leaf development.",
            "No obvious disease symptoms."
        ],
        "management": [
            "Maintain appropriate soil moisture.",
            "Use healthy seed potatoes.",
            "Monitor for pests and diseases.",
            "Maintain balanced crop nutrition."
        ]
    },

    "Tomato_Bacterial_spot": {
        "crop": "Tomato",
        "type": "Bacterial Disease",
        "symptoms": [
            "Small dark spots on leaves.",
            "Yellow halos around some lesions.",
            "Spots on stems and fruits may occur.",
            "Leaf yellowing and drop."
        ],
        "management": [
            "Remove infected plant material.",
            "Avoid working with wet plants.",
            "Disinfect tools.",
            "Avoid overhead irrigation.",
            "Use healthy seedlings."
        ]
    },

    "Tomato_Early_blight": {
        "crop": "Tomato",
        "type": "Fungal Disease",
        "symptoms": [
            "Brown circular leaf spots.",
            "Concentric rings inside lesions.",
            "Yellowing of surrounding tissue.",
            "Older leaves are often affected first."
        ],
        "management": [
            "Remove infected lower leaves.",
            "Improve airflow around plants.",
            "Avoid overhead watering.",
            "Remove crop debris.",
            "Practice crop rotation."
        ]
    },

    "Tomato_Late_blight": {
        "crop": "Tomato",
        "type": "Oomycete Disease",
        "symptoms": [
            "Large irregular dark lesions.",
            "Water-soaked leaf patches.",
            "White growth may appear under humid conditions.",
            "Rapid plant deterioration."
        ],
        "management": [
            "Inspect nearby plants.",
            "Remove infected material safely.",
            "Avoid wetting foliage.",
            "Improve airflow.",
            "Seek prompt local agricultural advice."
        ]
    },

    "Tomato_Leaf_Mold": {
        "crop": "Tomato",
        "type": "Fungal Disease",
        "symptoms": [
            "Yellow patches on upper leaf surfaces.",
            "Olive-green or grey growth underneath leaves.",
            "Leaf curling.",
            "Leaf drying in severe cases."
        ],
        "management": [
            "Improve ventilation.",
            "Reduce excessive humidity.",
            "Avoid wetting foliage.",
            "Remove heavily affected leaves.",
            "Maintain appropriate plant spacing."
        ]
    },

    "Tomato_Septoria_leaf_spot": {
        "crop": "Tomato",
        "type": "Fungal Disease",
        "symptoms": [
            "Small circular spots on leaves.",
            "Light grey or tan centres.",
            "Dark margins around spots.",
            "Premature leaf drop."
        ],
        "management": [
            "Remove infected lower leaves.",
            "Avoid overhead irrigation.",
            "Remove crop residues.",
            "Maintain good airflow.",
            "Practice crop rotation."
        ]
    },

    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "crop": "Tomato",
        "type": "Pest",
        "symptoms": [
            "Tiny yellow or white speckles on leaves.",
            "Fine webbing underneath leaves.",
            "Leaf bronzing.",
            "Leaf drying in severe infestations."
        ],
        "management": [
            "Inspect leaf undersides.",
            "Monitor nearby plants.",
            "Remove heavily infested leaves.",
            "Consider integrated pest management.",
            "Seek local advice about suitable controls."
        ]
    },

    "Tomato__Target_Spot": {
        "crop": "Tomato",
        "type": "Fungal Disease",
        "symptoms": [
            "Brown circular lesions.",
            "Concentric target-like patterns.",
            "Yellowing around lesions.",
            "Leaf deterioration."
        ],
        "management": [
            "Remove infected leaves.",
            "Improve air circulation.",
            "Avoid prolonged leaf wetness.",
            "Remove crop residues.",
            "Consult local agricultural experts."
        ]
    },

    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "crop": "Tomato",
        "type": "Viral Disease",
        "symptoms": [
            "Upward curling of leaves.",
            "Yellowing of leaf margins.",
            "Reduced leaf size.",
            "Stunted plant growth.",
            "Reduced fruit production."
        ],
        "management": [
            "Monitor for whiteflies.",
            "Use healthy seedlings.",
            "Remove severely affected plants according to local guidance.",
            "Control weeds around the crop.",
            "Use appropriate vector management practices."
        ]
    },

    "Tomato__Tomato_mosaic_virus": {
        "crop": "Tomato",
        "type": "Viral Disease",
        "symptoms": [
            "Mosaic patterns of light and dark green.",
            "Leaf distortion.",
            "Uneven leaf development.",
            "Reduced plant growth."
        ],
        "management": [
            "Use certified healthy seeds.",
            "Disinfect gardening tools.",
            "Avoid handling healthy plants after infected plants.",
            "Remove affected plants according to local guidance.",
            "Maintain field hygiene."
        ]
    },

    "Tomato_healthy": {
        "crop": "Tomato",
        "type": "Healthy",
        "symptoms": [
            "Green leaves.",
            "Normal leaf shape.",
            "No obvious disease lesions.",
            "Normal plant development."
        ],
        "management": [
            "Maintain balanced irrigation.",
            "Provide suitable nutrition.",
            "Monitor for pests and diseases.",
            "Maintain good airflow."
        ]
    }
}


# ==================================================
# CROP SELECTION
# ==================================================

st.subheader("Explore Plant Diseases")

selected_crop = st.selectbox(
    "🌱 Select Crop",
    ["Pepper", "Potato", "Tomato"],
    index=0
)

# Filter database according to selected crop
filtered_diseases = {
    disease_name: details
    for disease_name, details in DISEASES.items()
    if (
        details["crop"] == "Bell Pepper"
        if selected_crop == "Pepper"
        else details["crop"] == selected_crop
    )
}

st.write(
    f"**{len(filtered_diseases)} conditions available for {selected_crop}**"
)


# ==================================================
# DISEASE SELECTION
# ==================================================

st.subheader("Select Disease")

selected_disease = st.selectbox(
    "Choose a disease or condition",
    list(filtered_diseases.keys()),
    format_func=lambda name: name.replace("_", " ")
)

details = filtered_diseases[selected_disease]

st.divider()

st.subheader(selected_disease.replace("_", " "))

col1, col2 = st.columns(2)

with col1:
    st.metric("Affected Crop", details["crop"])

with col2:
    st.metric("Condition Type", details["type"])

st.divider()


# ==================================================
# SYMPTOMS AND MANAGEMENT
# ==================================================

left, right = st.columns(2)

with left:
    st.markdown("### 🔍 Common Symptoms")

    for symptom in details["symptoms"]:
        st.markdown(f"- {symptom}")

with right:
    st.markdown("### 🌱 General Management")

    for action in details["management"]:
        st.markdown(f"- {action}")

st.divider()

st.info(
    "This guide provides general educational information. "
    "Symptoms can overlap between diseases. Confirm suspected "
    "diseases with a qualified agricultural expert before "
    "taking treatment decisions."
)


# ==================================================
# DATABASE SUMMARY
# ==================================================

st.divider()

st.subheader("Knowledge Base Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Classes", "15")

with col2:
    st.metric("Crop Groups", "3")

with col3:
    st.metric("Healthy Classes", "3")


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "PlantCare AI | Plant Disease Knowledge Centre | "
    "Educational Reference"
)
