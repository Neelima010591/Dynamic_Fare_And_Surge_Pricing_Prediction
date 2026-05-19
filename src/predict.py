import joblib
import pandas as pd


def predict_surge_price():

    # Load trained model
    model = joblib.load(
        "models/fare_prediction_model.pkl"
    )

    # Example input data
    sample_data = pd.DataFrame({

        "passenger_count": [2],

        "trip_distance": [6.5],

        "pickup_hour": [18],

        "pickup_weekday": [5],

        "trip_duration": [25],

        "payment_type": [1],

        "store_and_fwd_flag": [0],

        "is_weekend": [1]

    })

    # Prediction
    prediction = model.predict(sample_data)

    print(
        "Predicted Fare Amount:",
        prediction[0]
    )