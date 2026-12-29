
import os
import numpy as np
import tensorflow as tf

from PIL import Image
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input
from tensorflow.keras.layers import Input, GlobalAveragePooling2D, Dense, Dropout
from tensorflow.keras.models import Model

IMG_SIZE = (224, 224)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WEIGHTS_PATH = os.path.join(
    BASE_DIR, "models", "best_resnet50.weights.h5"
)

CLASS_NAMES = [
    "Pepper__bell___Bacterial_spot",
    "Pepper__bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Tomato_Bacterial_spot",
    "Tomato_Early_blight",
    "Tomato_Late_blight",
    "Tomato_Leaf_Mold",
    "Tomato_Septoria_leaf_spot",
    "Tomato_Spider_mites_Two_spotted_spider_mite",
    "Tomato__Target_Spot",
    "Tomato__Tomato_YellowLeaf__Curl_Virus",
    "Tomato__Tomato_mosaic_virus",
    "Tomato_healthy"
]


def load_model():
    if not os.path.exists(WEIGHTS_PATH):
        raise FileNotFoundError(
            f"Model weights not found: {WEIGHTS_PATH}"
        )

    base_model = ResNet50(
        weights=None,
        include_top=False,
        input_shape=(224, 224, 3)
    )

    inputs = Input(shape=(224, 224, 3))
    x = base_model(inputs, training=False)
    x = GlobalAveragePooling2D()(x)
    x = Dense(256, activation="relu")(x)
    x = Dropout(0.5)(x)
    outputs = Dense(15, activation="softmax")(x)

    model = Model(inputs, outputs)

    model.load_weights(WEIGHTS_PATH)

    print("ResNet50 weights loaded successfully!")

    return model


def preprocess_image(image):
    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)

    image_array = np.array(image, dtype=np.float32)
    image_array = preprocess_input(image_array)
    image_array = np.expand_dims(image_array, axis=0)

    return image_array


def predict_disease(model, image):
    processed_image = preprocess_image(image)

    predictions = model.predict(processed_image, verbose=0)

    predicted_index = int(np.argmax(predictions[0]))

    return {
        "class_name": CLASS_NAMES[predicted_index],
        "confidence": float(predictions[0][predicted_index]) * 100,
        "all_probabilities": predictions[0].tolist()
    }
