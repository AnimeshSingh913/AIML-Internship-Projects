# Brain Tumor Detection Using CNN

## Project Overview

This project uses a Convolutional Neural Network (CNN) to classify brain MRI images into four categories:

- Glioma Tumor
- Meningioma Tumor
- No Tumor
- Pituitary Tumor

The model is trained on MRI images and can automatically predict the type of brain tumor from unseen MRI scans.

---

## Objectives

- Build a CNN model for brain tumor classification.
- Perform image preprocessing and data augmentation.
- Train and evaluate the model.
- Predict brain tumor classes from MRI images.
- Save the trained model for future use.

---

## Dataset

Dataset Name:

**Brain Tumor Classification (MRI)**

Dataset Link:

https://www.kaggle.com/datasets/sartajbhuvaji/brain-tumor-classification-mri

Dataset Structure:

```

Training/
├── glioma_tumor
├── meningioma_tumor
├── no_tumor
└── pituitary_tumor

Testing/
├── glioma_tumor
├── meningioma_tumor
├── no_tumor
└── pituitary_tumor

```

---

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Google Colab

---

## CNN Architecture

- Convolution Layer
- Max Pooling Layer
- Convolution Layer
- Max Pooling Layer
- Convolution Layer
- Max Pooling Layer
- Convolution Layer
- Max Pooling Layer
- Flatten Layer
- Dense Layer
- Dropout Layer
- Dense Layer
- Softmax Output Layer

---

## Model Training

- Image Size: 150 × 150
- Batch Size: 32
- Optimizer: Adam
- Loss Function: Categorical Crossentropy
- Epochs: 15

---

## Project Workflow

1. Import Libraries
2. Mount Google Drive
3. Load Dataset
4. Data Preprocessing
5. Data Augmentation
6. Build CNN Model
7. Train Model
8. Evaluate Model
9. Predict MRI Images
10. Save Model

---

## Results

The CNN model successfully classified brain MRI images into four categories with high accuracy. The model demonstrates the effectiveness of deep learning techniques in medical image classification.

---

## Future Improvements

- Train using a larger MRI dataset.
- Apply Transfer Learning using ResNet50 or EfficientNet.
- Deploy using Flask or Streamlit.
- Improve accuracy through hyperparameter tuning.

---

## Author

Animesh Singh Rathore

B.Tech Computer Science and Engineering (AI & ML)

VIT Bhopal University