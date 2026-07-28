# 🚀 AI/ML Internship Projects Suite

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.0+-ff69b4.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.0+-orange.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Welcome to the central repository for the **MPOnline AI/ML Internship (Batch 2(B))** project portfolio, developed under the mentorship of **Nishant Srivastava**.

This suite contains **9 complete, end-to-end projects** covering Machine Learning, Deep Learning, Computer Vision, Reinforcement Learning, Generative AI (RAG), and Recommendation Systems.

---

## 📑 Portfolio Table of Contents

| # | Project Name | Domain | Key Technologies | Quick Link |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **Adult Census Income Classification** | ML Classification | Pandas, Scikit-Learn, Seaborn | [View Project](./Adult-Census-Income-Classification) |
| **02** | **Brain Tumor Detection MRI** | Deep Learning / Medical Vision | TensorFlow/Keras, CNN, OpenCV | [View Project](./Brain-Tumor-Detection-MRI) |
| **03** | **Car Price Predictor** | End-to-End Web App & ML Regression | Flask, Scikit-Learn, Render | [View Project](./Car%20price%20predictor(end-to-end%20render%20deployed)) |
| **04** | **CartPole RL using DQN** | Reinforcement Learning | PyTorch, Gymnasium, DQN | [View Project](./CartPole-Reinforcement-Learning-DQN) |
| **05** | **CIFAR-10 Image Classification** | Computer Vision | TensorFlow/Keras, CNN, Augmentation | [View Project](./Cifar-10_Image_Classification_CNN) |
| **06** | **RecallAI RAG Chatbot** | Generative AI & Vector Search | Flask, LangChain, FAISS, Gemini API | [View Project](./RecallAI-RAG-Chatbot) |
| **07** | **Face Recognition CNN (LFW)** | Transfer Learning Vision | MobileNetV2, OpenCV, Scikit-Learn | [View Project](./Face-Recognition-CNN-LFW) |
| **08** | **Lunar Lander RL** | Reinforcement Learning | Stable-Baselines3 (PPO), Gymnasium | [View Project](./Lunar-Lander-Stable-Baselines3) |
| **09** | **Movie Recommendation System** | Recommendation Systems | Surprise, SVD, Collaborative Filtering | [View Project](./Movie-Recommendation-System) |

---

## 🛠️ Technology Stack Matrix

```text
               ┌─────────────────────────────────────────────────────────┐
               │              AI & ML INTERNSHIP TECH STACK             │
               └────────────────────────────┬────────────────────────────┘
                                            │
    ┌───────────────────────┬───────────────┴───────────────┬───────────────────────┐
    ▼                       ▼                               ▼                       ▼
Machine Learning       Deep Learning               Reinforcement Learning      Generative AI
 - Scikit-Learn         - TensorFlow / Keras        - PyTorch / Gymnasium       - LangChain
 - Pandas / NumPy       - PyTorch / MobileNetV2     - DQN / Stable-Baselines3   - FAISS Vector DB
 - XGBoost / Random F.  - OpenCV Image Pipelines    - PPO Policy Gradients      - Google Gemini API
```

---

## 📂 Detailed Project Summaries

### 1. 📊 Adult Census Income Classification
Predicts whether an individual earns more than **$50K/year** based on demographic census attributes using Scikit-Learn models (Logistic Regression, Random Forest, XGBoost). Includes extensive EDA, hyperparameter tuning, and ROC-AUC evaluation.
- 🔗 **Documentation**: [Adult Census Income README](./Adult-Census-Income-Classification/README.md)

### 2. 🧠 Brain Tumor Detection MRI
Convolutional Neural Network (CNN) classifying brain MRI scans into 4 distinct medical categories (*Glioma*, *Meningioma*, *No Tumor*, *Pituitary*). Demonstrates custom CNN layer building, data augmentation, and loss optimization.
- 🔗 **Documentation**: [Brain Tumor Detection README](./Brain-Tumor-Detection-MRI/README.md)

### 3. 🚗 Car Price Predictor (Deployed Web App)
Full-stack machine learning application using a Random Forest Regressor to estimate used vehicle selling prices based on CarDekho dataset features. Features a responsive Flask web UI hosted live on Render.
- 🔗 **Documentation**: [Car Price Predictor README](./Car%20price%20predictor(end-to-end%20render%20deployed)/README.md)
- 🌐 **Live Application**: [Render App](https://car-price-prediction-system-4h1p.onrender.com)

### 4. 🏎️ CartPole RL using Deep Q-Network (DQN)
Reinforcement learning implementation in PyTorch solving Gymnasium's `CartPole-v1` control task. Integrates Experience Replay Buffer, Target Network, and Epsilon-Greedy Exploration schedules.
- 🔗 **Documentation**: [CartPole DQN README](./CartPole-Reinforcement-Learning-DQN/README.md)

### 5. 🖼️ CIFAR-10 Image Classification CNN
Deep Learning image classifier trained on 60,000 $32 \times 32$ color images across 10 object classes using TensorFlow/Keras CNN architecture with Batch Normalization and Dropout regularization.
- 🔗 **Documentation**: [CIFAR-10 CNN README](./Cifar-10_Image_Classification_CNN/README.md)

### 6. 🤖 RecallAI – RAG Chatbot
Production-grade Retrieval-Augmented Generation (RAG) assistant allowing document/PDF ingestion, FAISS vector embeddings search, and context-aware responses powered by Google Gemini API and a Flask frontend.
- 🔗 **Documentation**: [RecallAI Chatbot README](./RecallAI-RAG-Chatbot/README.md)

### 7. 👤 Face Recognition CNN (LFW Dataset)
Facial identification system utilizing Transfer Learning with MobileNetV2 pretrained on ImageNet to identify 62 target individuals from the Labeled Faces in the Wild (LFW) dataset.
- 🔗 **Documentation**: [Face Recognition LFW README](./Face-Recognition-CNN-LFW/README.md)

### 8. 🚀 Lunar Lander RL (Stable-Baselines3)
Reinforcement Learning agent trained with Proximal Policy Optimization (PPO) using Stable-Baselines3 to safely land a module on the lunar surface in Gymnasium's `LunarLander-v2`. Includes reward graphing and video recording scripts.
- 🔗 **Documentation**: [Lunar Lander SB3 README](./Lunar-Lander-Stable-Baselines3/README.md)

### 9. 🎬 Movie Recommendation System
Collaborative filtering recommendation engine built using Singular Value Decomposition (SVD) from the Surprise library on the MovieLens dataset. Computes matrix factorization to output top-N movie recommendations.
- 🔗 **Documentation**: [Movie Recommendation README](./Movie-Recommendation-System/README.md)

---

## ⚡ Quick Start Guide

### Prerequisites
- **Python**: `3.8` or higher
- **Git**: Installed on system
- **Virtual Environment**: Recommended (`venv` or `conda`)

### Installation & Execution

1. **Clone the repository**:
   ```bash
   git clone https://github.com/AnimeshSingh913/AIML-Internship-Projects.git
   cd AIML-Internship-Projects
   ```

2. **Navigate to any target project**:
   ```bash
   cd RecallAI-RAG-Chatbot
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Follow individual project instructions**:  
   Refer to each project's dedicated `README.md` for specific execution scripts or notebook launch commands.

---

## 👨‍💻 Author Information

**Animesh Singh Rathore**  
🎓 B.Tech Computer Science and Engineering (Artificial Intelligence & Machine Learning)  
🏫 **VIT Bhopal University**  
📌 **Registration No**: 23BAI11026  
📌 **Application No**: IN26012607  
📌 **Batch**: MPOnline AI/ML Internship Batch 2(B)  

- 🔗 **GitHub**: [github.com/AnimeshSingh913](https://github.com/AnimeshSingh913)
- 💼 **LinkedIn**: [linkedin.com/in/animesh-singh-rathore](https://www.linkedin.com/in/animesh-singh-rathore)
- 📧 **Email**: animesh84455@gmail.com

---

## 📜 License

This repository is released under the **MIT License**. See [LICENSE](./LICENSE) for full details.