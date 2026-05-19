# Dynamic Fare & Surge Pricing Prediction

A Machine Learning based web application that predicts dynamic fare surge multiplier using trip details and ride-related features.

---

# Project Overview

This project uses Machine Learning algorithms to predict surge pricing / fare multiplier based on ride conditions such as:

- Passenger Count
- Trip Distance
- Pickup Hour
- Pickup Weekday
- Trip Duration
- Payment Type
- Store and Forward Flag
- Weekend Indicator

The project includes:

- Data Preprocessing
- Feature Engineering
- Visualization
- Model Training
- Model Evaluation
- Prediction System
- Flask Web Application
- Docker Containerization

---

# Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- HTML
- CSS
- Docker

---

# Project Structure

```text
Dynamic_Fare_And_Surge_Pricing_Prediction/
│
├── app/
│   ├── app.py
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   ├── models/
│   │   └── fare_prediction_model.pkl
│
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── visualization.py
│   ├── model_training.py
│   ├── evaluation.py
│   └── predict.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

---

# Features

- Data preprocessing pipeline
- Feature engineering workflow
- Interactive visualizations
- Machine Learning model training
- Model evaluation metrics
- Dynamic fare prediction
- Flask-based web interface
- Docker deployment support

---

# Dataset Features

| Feature | Description |
|---------|-------------|
| passenger_count | Number of passengers |
| trip_distance | Distance traveled |
| pickup_hour | Pickup hour (0-23) |
| pickup_weekday | Day of the week |
| trip_duration | Total trip duration |
| payment_type | Payment method type |
| store_and_fwd_flag | Store and forward indicator |
| is_weekend | Weekend indicator |

---

# Workflow

## 1. Data Preprocessing

The `data_preprocessing.py` file handles:

- Missing value handling
- Data cleaning
- Data transformation
- Duplicate removal

---

## 2. Feature Engineering

The `feature_engineering.py` file performs:

- Time-based feature extraction
- Weekend feature creation
- Trip duration calculations
- Feature selection

---

## 3. Visualization

The `visualization.py` file creates:

- Correlation heatmaps
- Distribution plots
- Fare trend visualizations
- Feature importance graphs

---

## 4. Model Training

The `model_training.py` file handles:

- Train-test split
- Model training
- Random Forest Regressor implementation
- Model saving using Joblib

---

## 5. Evaluation

The `evaluation.py` file calculates:

- MAE (Mean Absolute Error)
- MSE (Mean Squared Error)
- RMSE (Root Mean Squared Error)
- R² Score

---

## 6. Prediction

The `predict.py` file is used for:

- Loading trained model
- Accepting user input
- Predicting surge multiplier

---

# Flask Application

The Flask web application allows users to:

- Enter ride details
- Predict dynamic fare surge multiplier
- View prediction results instantly

---

# Installation

## 1. Clone Repository

```bash
git clone <repository_url>
```

---

## 2. Navigate to Project Directory

```bash
cd Dynamic_Fare_And_Surge_Pricing_Prediction
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Flask Application

```bash
python app/app.py
```

Open in browser:

```text
http://localhost:5000
```

---

# Docker Setup

## Build Docker Image

```bash
docker build -t fare-surge-app .
```

---

## Run Docker Container

```bash
docker run -p 8000:5000 fare-surge-app
```

Open in browser:

```text
http://localhost:8000
```

---

# Machine Learning Model

The project uses:

- Random Forest Regressor

for predicting dynamic surge pricing.

---

# Future Enhancements

- Real-time API integration
- Cloud deployment
- Better frontend UI
- Advanced feature engineering
- Hyperparameter tuning
- Live traffic/weather integration

---

