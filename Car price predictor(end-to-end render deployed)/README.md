# Car Price Prediction System

A machine learning web application that predicts the selling price of used cars based on vehicle details such as brand, model, fuel type, transmission, ownership, and manufacturing year. The project uses a Random Forest Regressor and is deployed using Flask on Render.

## Live Demo

**Live Deployment:** https://car-price-prediction-system-4h1p.onrender.com

## Features

- Predicts the selling price of used cars
- Random Forest Regression model for accurate predictions
- Data preprocessing and feature engineering pipeline
- Interactive web interface built with Flask
- Responsive frontend using HTML, CSS, and JavaScript
- Model evaluation with performance metrics
- Ready for deployment on cloud platforms

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- HTML
- CSS
- JavaScript

## Project Structure

```text
Car-Price-Predictor/
│
├── models/
│   ├── random_forest_model.pkl
│   ├── feature_columns.pkl
│   └── label_encoders.pkl
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── utils/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── model.py
│   ├── evaluation.py
│   └── visualization.py
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Dataset

The project is trained using the **CarDekho Used Car Dataset**.

Dataset Link:

https://www.kaggle.com/datasets/manishkr1754/cardekho-used-car-data

## Installation

Clone the repository:

```bash
git clone https://github.com/AnimeshSingh913/Car-Price-Predictor.git
```

Move to the project directory:

```bash
cd Car-Price-Predictor
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Machine Learning Workflow

- Data Cleaning
- Data Preprocessing
- Feature Engineering
- Label Encoding
- Model Training using Random Forest Regressor
- Model Evaluation
- Model Serialization
- Flask Integration
- Deployment on Render

## Model

**Algorithm Used:**

- Random Forest Regressor

The trained model is stored inside the `models/` directory and is loaded by the Flask application to generate predictions.

## Results

The trained model provides reliable price predictions by learning patterns from historical used car data. The web application allows users to enter vehicle information and instantly receive an estimated selling price.

## Future Improvements

- Support additional regression models
- Hyperparameter tuning for improved accuracy
- Add visual analytics dashboard
- Include more vehicle attributes
- Deploy using Docker and CI/CD pipeline

## Author

**Animesh Singh Rathore**

B.Tech Computer Science and Engineering (Artificial Intelligence & Machine Learning)

VIT Bhopal University

GitHub: https://github.com/AnimeshSingh913

## License

This project is licensed under the MIT License.