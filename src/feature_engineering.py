from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


def feature_engineering(df):

    # Pickup hour
    df["pickup_hour"] = (
        df["tpep_pickup_datetime"].dt.hour
    )

    # Pickup weekday
    df["pickup_weekday"] = (
        df["tpep_pickup_datetime"].dt.weekday
    )

    # Weekend
    df["is_weekend"] = df[
        "pickup_weekday"
    ].apply(lambda x: 1 if x >= 5 else 0)

    # Trip duration
    df["trip_duration"] = (
        df["tpep_dropoff_datetime"]
        - df["tpep_pickup_datetime"]
    ).dt.total_seconds() / 60

    # Label Encoding
    encoder = LabelEncoder()

    df["payment_type"] = encoder.fit_transform(
        df["payment_type"].astype(str)
    )

    df["store_and_fwd_flag"] = encoder.fit_transform(
        df["store_and_fwd_flag"].astype(str)
    )

    # Create surge multiplier
    peak_hours = [7, 8, 9, 17, 18, 19]

    def surge(hour):
        if hour in peak_hours:
            return 1.5
        return 1.0

    df["surge_multiplier"] = df[
        "pickup_hour"
    ].apply(surge)

    # Features
    features = [
        "passenger_count",
        "trip_distance",
        "pickup_hour",
        "pickup_weekday",
        "trip_duration",
        "payment_type",
        "store_and_fwd_flag",
        "is_weekend"
    ]

    X = df[features]

    y = df["fare_amount"]
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    return X_train, X_test, y_train, y_test