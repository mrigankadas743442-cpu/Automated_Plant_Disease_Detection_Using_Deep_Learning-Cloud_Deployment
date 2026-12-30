
# 🌿 Plant Disease Detection

### Deep Learning-Based Plant Disease Classification Using CNN and ResNet50

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.18.0-orange?logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-Deep_Learning-red?logo=keras&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Community_Cloud-FF4B4B?logo=streamlit&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?logo=github&logoColor=white)
![Status](https://img.shields.io/badge/Status-Deployed-brightgreen)

### 🚀 [Launch Live Application](https://automated-plantdisease-detection743442.streamlit.app/)


---

## 📌 Project Overview

Plant Disease Detection is a deep learning-based computer vision project designed to automatically identify plant diseases from leaf images.

The project uses a dataset containing 20,638 images distributed across 15 classes belonging to three crop groups:

- Pepper
- Potato
- Tomato

Two deep learning architectures were implemented and compared:

1. **Custom CNN** – A convolutional neural network developed for plant disease classification.
2. **ResNet50** – A pretrained deep residual network using transfer learning.

ResNet50 was selected as the primary model because of its superior recorded test performance.

An interactive Streamlit application allows users to upload leaf images, obtain disease predictions, view confidence scores, and explore disease information.

**Task Scope:** This project performs image classification. It identifies the most likely disease category from an input image; it does not perform object detection or disease segmentation.

## 🎯 Problem Statement

Plant diseases can significantly affect agricultural productivity and crop quality. Traditional disease identification often depends on manual observation and agricultural expertise, which can be time-consuming and sometimes inaccurate.

This project addresses these challenges by developing an automated plant disease classification system using deep learning and computer vision. It aims to provide a faster and more accessible approach to identifying plant diseases from leaf images.

## ✨ Key Features

- Classification of 15 plant disease and healthy categories.
- Support for Pepper, Potato, and Tomato crops.
- Two deep learning models: Custom CNN and ResNet50.
- Image upload for disease prediction.
- Camera-based image capture.
- Prediction confidence scores.
- Top-three disease predictions.
- Grad-CAM-based AI explainability.
- Disease guide with symptoms and management information.
- Model performance comparison and visualization.
- Interactive multi-page Streamlit application.
- Cloud deployment through Streamlit Community Cloud.

## 🧠 Model Performance

The following results are based on the recorded evaluation of the held-out test dataset.

| Evaluation Metric | Custom CNN | ResNet50 |
|---|---:|---:|
| Test Accuracy | 70.25% | **94.61%** |
| Weighted Precision | 0.9217 | 94.82% |
| Weighted Recall | 73.00% | 94.61% |
| Weighted F1-Score | 70.00% | 94.65% |
| Test Loss | 0.9217 | 0.1876 |

**Selected Primary Model: ResNet50**

ResNet50 achieved the highest recorded test accuracy and demonstrated stronger classification performance than the Custom CNN.

### Important Evaluation Note

The reported results represent performance on the available test dataset. They do not guarantee identical performance on every real-world plant image. Further evaluation using diverse field images is recommended.

## 📊 Dataset Description

The dataset contains 20,638 plant leaf images belonging to 15 classes.

| Dataset | Number of Images | Percentage |
|---|---:|---:|
| Training | 14,446 | 70% |
| Validation | 3,096 | 15% |
| Testing | 3,096 | 15% |
| **Total** | **20,638** | **100%** |

### Supported Crop Categories

| Crop | Number of Classes |
|---|---:|
| Pepper | 2 |
| Potato | 3 |
| Tomato | 10 |
| **Total** | **15** |

### Image Preprocessing

- Image format: JPEG
- Input image dimensions: 224 × 224 pixels
- Color channels: RGB
- Dataset partition: Training, validation, and testing
- Batch size used during training: 32

## 🖥️ Application Features

### 1. Home Dashboard

Provides an overview of the project, dataset statistics, model accuracy, and available application features.

### 2. Disease Detection

Users can upload or capture a plant leaf image to receive a predicted disease category, confidence score, and top-three predictions.

### 3. AI Explainability

Uses Grad-CAM visualization to highlight important image regions that influence the ResNet50 model's prediction.

### 4. Model Performance

Displays evaluation results and compares the Custom CNN and ResNet50 models.

### 5. Disease Guide

Provides information about supported plant diseases, symptoms, and general management practices.

### 6. About Project

Presents the dataset description, project objectives, methodology, model architecture, technologies, and evaluation results.

## ⚙️ Technology Stack

| Area | Tools / Libraries |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow, Keras |
| Model Architectures | Custom CNN, ResNet50 |
| Image Processing | Pillow, OpenCV |
| Numerical Computing | NumPy |
| Data Analysis | Pandas |
| Visualization | Matplotlib |
| Web Application | Streamlit |
| Machine Learning | Scikit-learn |
| Development Environment | Google Colab, VS Code |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## 🔄 Project Workflow

```text
       Plant Leaf Image Dataset
                 |
                 ▼
         Data Preprocessing
                 |
                 ▼
       Image Resizing (224×224)
                 |
                 ▼
        Dataset Preparation
                 |
          ┌──────┴──────┐
          ▼             ▼
      Custom CNN     ResNet50
          |             |
          ▼             ▼
       Training      Transfer Learning
          |             |
          └──────┬──────┘
                 ▼
        Model Evaluation
                 |
                 ▼
       Performance Comparison
                 |
                 ▼
        Select ResNet50
                 |
                 ▼
       Streamlit Web Application
                 |
          ┌──────┴──────┐
          ▼             ▼
      Image Upload   Camera Capture
          |             |
          └──────┬──────┘
                 ▼
        Disease Classification
                 |
                 ▼
       Prediction and Confidence
                 |
                 ▼
          Grad-CAM Analysis
```

## 🗂️ Project Structure

```text
Plant_Disease_Detection/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── models/
│   ├── best_resnet50.keras
│   └── best_resnet50.weights.h5
│
├── pages/
│   ├── home.py
│   ├── disease_detection.py
│   ├── ai_explainability.py
│   ├── model_performance.py
│   ├── disease_guide.py
│   └── about_project.py
│
└── utils/
    ├── __init__.py
    └── prediction.py
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/mrigankadas743442-cpu/Automated_Plant_Disease_Detection_Using_Deep_Learning-Cloud_Deployment.git
```

### 2. Navigate to the project directory

```bash
cd Automated_Plant_Disease_Detection_Using_Deep_Learning-Cloud_Deployment
```

### 3. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
python -m streamlit run app.py
```

The application will normally open at:

```text
http://localhost:8501
```

**Note:** The trained ResNet50 model files must be available in the `models/` directory.

## 🌐 Live Deployment

The application is deployed using Streamlit Community Cloud.

- **Live Application:** https://automated-plantdisease-detection743442.streamlit.app/
- **GitHub Repository:** https://github.com/mrigankadas743442-cpu/Automated_Plant_Disease_Detection_Using_Deep_Learning-Cloud_Deployment

## 🔮 Future Improvements

- Expand the dataset to include additional crop varieties.
- Improve classification using larger and more diverse real-world datasets.
- Develop a mobile application for easier accessibility.
- Add multilingual support for farmers.
- Improve model interpretability and prediction reliability.
- Integrate additional disease management recommendations.
- Explore real-time plant disease monitoring.

## 📝 Conclusion

This project demonstrates an end-to-end deep learning workflow for automated plant disease classification. Two models were implemented and evaluated, with ResNet50 achieving 94.61% test accuracy compared with 70.25% for the Custom CNN.

The Streamlit application makes the trained model accessible through image uploading, camera capture, disease prediction, confidence scoring, Grad-CAM explainability, and disease information.

Overall, the project highlights the potential of deep learning and computer vision in supporting agricultural disease identification and developing intelligent agricultural assistance systems.

---

## 👨‍💻 Author

**Mriganka Das**

MCA Graduate | AI/ML & Data Science Enthusiast

- **GitHub:** https://github.com/mrigankadas743442-cpu

**Plant Disease Detection**

*Built with Python, TensorFlow, Keras, ResNet50, and Streamlit.*

[Live Demo](https://automated-plantdisease-detection743442.streamlit.app/) · [GitHub Repository](https://github.com/mrigankadas743442-cpu/Automated_Plant_Disease_Detection_Using_Deep_Learning-Cloud_Deployment)
