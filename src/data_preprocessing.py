import pandas as pd


def load_and_clean_data():

    # Load dataset
    df = pd.read_excel(
        "data/raw/Trip_Dataset.xlsx"
    )

    print(df.head())

    # Convert datetime columns
    df["tpep_pickup_datetime"] = pd.to_datetime(
        df["tpep_pickup_datetime"]
    )

    df["tpep_dropoff_datetime"] = pd.to_datetime(
        df["tpep_dropoff_datetime"]
    )

    # Remove invalid values
    df = df[df["fare_amount"] > 0]

    df = df[df["trip_distance"] > 0]

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    return df