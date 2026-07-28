# Movie Recommendation System using Singular Value Decomposition (SVD)

## Overview

This project implements a Movie Recommendation System using the Singular Value Decomposition (SVD) algorithm. The system analyzes historical user ratings to predict how users might rate unseen movies and recommends movies with the highest predicted ratings.

The project is built using Python and the Surprise library and uses the MovieLens Latest Small dataset. It covers the complete machine learning workflow, including data exploration, preprocessing, model training, evaluation, and recommendation generation.

---

## Problem Statement

With thousands of movies available on streaming platforms, users often find it difficult to discover content that matches their interests. Recommendation systems solve this problem by learning user preferences from historical interactions and suggesting movies that users are likely to enjoy.

This project builds a collaborative filtering recommendation system using the SVD algorithm to generate personalized movie recommendations.

---

## Objectives

- Understand and analyze the MovieLens dataset.
- Perform exploratory data analysis (EDA).
- Build a collaborative filtering recommendation model using SVD.
- Evaluate the model using RMSE and MAE.
- Generate personalized movie recommendations for users.

---

## Dataset

This project uses the **MovieLens Latest Small** dataset provided by the GroupLens Research Lab.

The dataset includes:

- movies.csv
- ratings.csv
- links.csv
- tags.csv

Dataset statistics:

- 100,000+ movie ratings
- 9,700+ movies
- 600+ users

The dataset is not included in this repository because it is publicly available.

### Download the Dataset

Official website:

https://grouplens.org/datasets/movielens/latest/

Direct download:

https://files.grouplens.org/datasets/movielens/ml-latest-small.zip

---

## How to Use the Dataset

1. Download the **MovieLens Latest Small** dataset from one of the links above.
2. Extract the ZIP file.
3. You will find the following files:
   - movies.csv
   - ratings.csv
   - links.csv
   - tags.csv
4. Open the notebook in **Google Colab**.
5. Upload these four CSV files using the **Files** panel in Google Colab before running the notebook.
6. Run all notebook cells in order.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Scikit-Surprise
- Google Colab

---

## Project Workflow

1. Import the required libraries.
2. Load the MovieLens dataset.
3. Explore and analyze the dataset.
4. Perform data preprocessing.
5. Visualize user ratings and movie statistics.
6. Train the SVD recommendation model.
7. Evaluate the model using RMSE and MAE.
8. Recommend unseen movies based on predicted ratings.

---

## Exploratory Data Analysis

The notebook includes:

- Dataset overview
- Missing value analysis
- Dataset statistics
- Rating distribution
- Most rated movies
- Genre distribution
- Average movie ratings
- Top-rated movies

These analyses provide insights into the dataset before building the recommendation model.

---

## Recommendation Algorithm

The recommendation system uses the **Singular Value Decomposition (SVD)** algorithm available in the Surprise library.

SVD is a collaborative filtering technique that learns hidden relationships between users and movies from historical ratings. It predicts ratings for movies that users have not watched and recommends the highest-rated unseen movies.

---

## Model Evaluation

The model is evaluated using the following metrics:

- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)

These metrics measure how accurately the model predicts user ratings.

---

## Features

- Data preprocessing
- Exploratory data analysis
- Rating distribution visualization
- Genre analysis
- Movie popularity analysis
- Collaborative filtering using SVD
- Personalized movie recommendations
- Model evaluation using RMSE and MAE

---

## Project Structure

```text
Movie-Recommendation-System/
│
├── Movie_Recommendation_System.ipynb
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Movie-Recommendation-System.git
```

Move to the project directory:

```bash
cd Movie-Recommendation-System
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Running the Project

1. Open the notebook in Google Colab.
2. Download the MovieLens dataset.
3. Upload the dataset files to your Colab session.
4. Run all notebook cells from top to bottom.
5. View the analysis, evaluation metrics, and movie recommendations.

---

## Example Recommendation

The trained model predicts ratings for movies that a user has not watched and recommends the movies with the highest predicted ratings.

Example:

| Movie Title | Predicted Rating |
|-------------|-----------------:|
| The Shawshank Redemption | 4.92 |
| The Godfather | 4.90 |
| The Dark Knight | 4.88 |
| Fight Club | 4.86 |
| Inception | 4.84 |

The recommendations may vary depending on the selected user and the trained model.

---

## Future Improvements

Possible enhancements include:

- Content-based recommendation system
- Hybrid recommendation system
- Movie poster integration using the TMDb API
- Flask or Streamlit web application
- User authentication
- Personalized dashboards
- Deep learning-based recommendation models

---

## Learning Outcomes

This project helped in understanding:

- Recommendation systems
- Collaborative filtering
- Singular Value Decomposition (SVD)
- Exploratory data analysis
- Data preprocessing
- Machine learning model evaluation
- Python-based machine learning workflow

---

## Author

**Animesh Singh Rathore**

Bachelor of Technology (B.Tech)  
Computer Science and Engineering (Artificial Intelligence & Machine Learning)  
VIT Bhopal University

This project was developed as part of an AI/ML internship to demonstrate the implementation of a collaborative filtering-based movie recommendation system using the SVD algorithm.

---

## License

This project is intended for educational and internship purposes.