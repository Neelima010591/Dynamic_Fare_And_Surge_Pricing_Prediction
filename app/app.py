from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load(
    "models/fare_prediction_model.pkl"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    passenger_count = int(
        request.form["passenger_count"]
    )

    trip_distance = float(
        request.form["trip_distance"]
    )

    pickup_hour = int(
        request.form["pickup_hour"]
    )

    pickup_weekday = int(
        request.form["pickup_weekday"]
    )

    trip_duration = float(
        request.form["trip_duration"]
    )

    payment_type = int(
        request.form["payment_type"]
    )

    store_and_fwd_flag = int(
        request.form["store_and_fwd_flag"]
    )

    is_weekend = int(
        request.form["is_weekend"]
    )

    # Create dataframe
    input_data = pd.DataFrame({

        "passenger_count": [passenger_count],

        "trip_distance": [trip_distance],

        "pickup_hour": [pickup_hour],

        "pickup_weekday": [pickup_weekday],

        "trip_duration": [trip_duration],

        "payment_type": [payment_type],

        "store_and_fwd_flag": [store_and_fwd_flag],

        "is_weekend": [is_weekend]

    })

    # Prediction
    prediction = model.predict(input_data)

    result = round(prediction[0], 2)

    return render_template(
        "index.html",
        prediction_text=f"Predicted Surge Multiplier: {result}"
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )