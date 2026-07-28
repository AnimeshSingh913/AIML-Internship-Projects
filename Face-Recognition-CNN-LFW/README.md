# 👤 Face Recognition using MobileNetV2 on LFW Dataset

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.0+-ff69b4.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📌 Project Overview

This project implements an end-to-end **Face Recognition System** leveraging **Transfer Learning** with a pretrained **MobileNetV2** CNN model architecture on the **Labeled Faces in the Wild (LFW)** dataset. The system automatically fetches facial image data, preprocesses facial bounding regions, performs label encoding across 62 target individuals, trains a feature extraction & classification network, and evaluates performance using accuracy metrics and confusion matrices.

---

## 🎯 Key Features

- 📥 **Automated Dataset Download**: Integrated with `KaggleHub` for smooth dataset retrieval.
- 🖼️ **Facial Image Preprocessing**: Resizing to $96 \times 96$, RGB normalization, and batch tensor preparation.
- 🧠 **MobileNetV2 Backbone**: Pretrained ImageNet weights utilized as a feature extractor to achieve high feature discrimination with lightweight parameter overhead.
- ⏱️ **Training Optimization**: Dynamic learning rate adjustment via `ReduceLROnPlateau`, early convergence detection via `EarlyStopping`, and automatic weight persistence (`ModelCheckpoint`).
- 📊 **Comprehensive Evaluation**: Training history plots (loss/accuracy curves), full classification report ($F_1$-score, precision, recall), and $62 \times 62$ confusion matrix visualizers.
- 🔮 **Sample Prediction Pipeline**: Random sample inference display comparing ground-truth target names against model predictions.

---

## 🛠️ Tech Stack & Dependencies

- **Language**: Python 3.8+
- **Deep Learning Framework**: TensorFlow / Keras (`tf.keras.applications.MobileNetV2`)
- **Computer Vision**: OpenCV (`cv2`)
- **Data & Utilities**: NumPy, Pandas, Scikit-Learn, KaggleHub
- **Visualization**: Matplotlib, Seaborn

---

## 📂 Project Structure

```text
Face-Recognition-CNN-LFW/
│
├── images/                  # Visual plots (training history, confusion matrix, predictions)
├── notebook/                # Jupyter notebook development environment
├── outputs/                 # Saved model weights (.h5 / .keras) and logs
├── image.png                # Result screenshot preview
├── README.md                # Project documentation
├── requirements.txt         # Dependencies file
└── .gitignore              # Git ignore configuration
```

---

## 📐 Network Architecture & Training Pipeline

### Model Pipeline
1. **Base Model**: `MobileNetV2(input_shape=(96, 96, 3), include_top=False, weights='imagenet')`
2. **Global Average Pooling**: `GlobalAveragePooling2D()` to collapse spatial dimensions into feature vectors.
3. **Dense FC Layer**: Dense layer ($256$ units) + ReLU + Dropout ($0.5$).
4. **Output Classification Layer**: Softmax Dense Layer ($62$ units corresponding to LFW individuals with $\ge 20$ sample faces).

### Training Configuration
- **Input Dimensions**: $96 \times 96 \times 3$
- **Total Classes**: 62 target individuals
- **Total Dataset Split**: $2,418$ Training Images ($80\%$) / $605$ Test Images ($20\%$)
- **Optimizer**: Adam ($\text{learning\_rate} = 1\text{e}-4$)
- **Loss Function**: Sparse Categorical Crossentropy

---

## 🚀 How to Run

1. **Clone the repository**:
   ```bash
   git clone https://github.com/AnimeshSingh913/AIML-Internship-Projects.git
   cd AIML-Internship-Projects/Face-Recognition-CNN-LFW
   ```

2. **Set up virtual environment & install requirements**:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Run Notebook or Script**:
   ```bash
   jupyter notebook notebook/Face_Recognition_LFW.ipynb
   ```

---

## 📊 Results & Visualizations

| Metric | Score |
| :--- | :--- |
| **Number of Classes** | 62 Individuals |
| **Training Samples** | 2,418 Images |
| **Testing Samples** | 605 Images |
| **Validation Accuracy** | **77.24%** |

### Training History (Loss & Accuracy)
![Training History](images/training_history.png)

### Confusion Matrix
![Confusion Matrix](images/confusion_matrix.png)

### Sample Predictions
![Sample Predictions](images/sample_predictions.png)

---

## 🔮 Future Improvements

- 📹 **Real-time Face Recognition**: Integrate OpenCV video stream for live camera inference.
- 📐 **Face Alignment & Bounding Box Detection**: Incorporate MTCNN or RetinaFace prior to MobileNetV2 embedding extraction.
- 🔑 **Deep Embedding Verification**: Implement Triplet Loss or ArcFace loss for open-set facial verification.
- 🌐 **Web Interface**: Build a Flask or Streamlit web frontend for instant facial identification uploads.

---

## 👨‍💻 Author

**Animesh Singh Rathore**  
B.Tech Computer Science and Engineering (Artificial Intelligence & Machine Learning)  
VIT Bhopal University  

GitHub: [AnimeshSingh913](https://github.com/AnimeshSingh913)  
LinkedIn: [Animesh Singh Rathore](https://www.linkedin.com/in/animesh-singh-rathore)

