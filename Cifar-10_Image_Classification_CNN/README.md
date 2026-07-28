# CIFAR-10 Image Classification using Convolutional Neural Networks (CNN)

An AI/ML project that uses a Convolutional Neural Network (CNN) to classify images from the CIFAR-10 dataset into one of ten object categories. The project demonstrates the complete deep learning workflow, including data preprocessing, model training, evaluation, and prediction using TensorFlow and Keras.

## Project Overview

Image classification is one of the most important applications of Deep Learning and Computer Vision. In this project, a CNN model is trained on the CIFAR-10 dataset to automatically recognize and classify images into ten different categories.

The project covers:

- Loading the CIFAR-10 dataset
- Data preprocessing
- Data augmentation
- Building a CNN model
- Training and validation
- Performance evaluation
- Confusion matrix
- Classification report
- Image prediction

## Dataset

**Dataset:** CIFAR-10

**Dataset Link:**

https://www.cs.toronto.edu/~kriz/cifar.html

The dataset is automatically downloaded using TensorFlow:

```python
from tensorflow.keras.datasets import cifar10

(X_train, y_train), (X_test, y_test) = cifar10.load_data()
```

### Dataset Information

- Total Images: 60,000
- Training Images: 50,000
- Testing Images: 10,000
- Image Size: 32 × 32 pixels
- Color Channels: RGB
- Number of Classes: 10

### Classes

- Airplane
- Automobile
- Bird
- Cat
- Deer
- Dog
- Frog
- Horse
- Ship
- Truck

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab

## Project Structure

```text
CIFAR10-CNN-Image-Classification/
│
├── CIFAR10_CNN.ipynb
├── README.md
├── requirements.txt
└── .gitignore
```

## CNN Architecture

- Convolutional Layers
- Batch Normalization
- Max Pooling Layers
- Dropout Layers
- Fully Connected Dense Layer
- Softmax Output Layer

## Workflow

1. Import Libraries
2. Load Dataset
3. Visualize Dataset
4. Data Preprocessing
5. Data Augmentation
6. Build CNN Model
7. Compile Model
8. Train Model
9. Evaluate Model
10. Plot Accuracy & Loss
11. Generate Confusion Matrix
12. Generate Classification Report
13. Predict Test Images

## Features

- Image Classification using CNN
- Automatic Dataset Loading
- Data Preprocessing
- Data Augmentation
- Batch Normalization
- Dropout Regularization
- Early Stopping
- Model Checkpoint
- Learning Rate Reduction
- Accuracy and Loss Visualization
- Confusion Matrix
- Classification Report
- Random Image Prediction

## Expected Results

- Training Accuracy: 90%+
- Test Accuracy: 85–90%

*Actual accuracy may vary depending on the training environment and hyperparameters.*

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/CIFAR10-CNN-Image-Classification.git
```

Navigate to the project directory:

```bash
cd CIFAR10-CNN-Image-Classification
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Open the notebook:

```text
CIFAR10_CNN.ipynb
```

## Learning Outcomes

This project demonstrates practical knowledge of:

- Deep Learning
- Convolutional Neural Networks (CNN)
- Computer Vision
- Image Classification
- TensorFlow & Keras
- Data Augmentation
- Model Evaluation

## Future Improvements

- Implement Transfer Learning using ResNet50 or EfficientNet
- Deploy the model using Streamlit or Flask
- Perform Hyperparameter Tuning
- Convert the model to TensorFlow Lite
- Real-time Image Classification using Webcam

## Author

**Animesh Singh Rathore**

B.Tech Computer Science Engineering (Artificial Intelligence & Machine Learning)

VIT Bhopal University

GitHub: https://github.com/AnimeshSingh913

LinkedIn: https://www.linkedin.com/in/animesh-singh-rathore