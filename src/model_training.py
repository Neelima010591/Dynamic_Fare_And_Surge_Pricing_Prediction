from sklearn.ensemble import RandomForestRegressor
import joblib
import os


def train_model(
    X_train,
    X_test,
    y_train
):

    # Model
    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    # Train
    model.fit(X_train, y_train)

    # Prediction
    y_pred = model.predict(X_test)

    # Create models folder
    os.makedirs("models", exist_ok=True)

    # Save model
    joblib.dump(
        model,
        "models/fare_prediction_model.pkl"
    )

    return model, y_pred