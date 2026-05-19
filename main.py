from src.data_preprocessing import load_and_clean_data
from src.feature_engineering import feature_engineering
from src.model_training import train_model
from src.evaluation import evaluate_model
from src.predict import predict_surge_price
from src.visualization import plot_visualizations


# Load data
df = load_and_clean_data()

# Feature engineering
X_train, X_test, y_train, y_test = feature_engineering(df)

# Train model
model, y_pred = train_model(
    X_train,
    X_test,
    y_train
)
plot_visualizations(df)

# Evaluate model
evaluate_model(
    y_test,
    y_pred
)

# Predict
predict_surge_price()