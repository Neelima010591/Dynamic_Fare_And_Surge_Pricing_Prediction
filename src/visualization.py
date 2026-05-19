import matplotlib.pyplot as plt
import seaborn as sns


def plot_visualizations(df):

    # Trip Distance Distribution
    plt.figure(figsize=(8, 5))

    sns.histplot(
        df["trip_distance"],
        bins=30,
        kde=True
    )

    plt.title("Trip Distance Distribution")

    plt.xlabel("Trip Distance")

    plt.ylabel("Frequency")

    plt.show()


    # Fare Amount Distribution
    plt.figure(figsize=(8, 5))

    sns.histplot(
        df["fare_amount"],
        bins=30,
        kde=True
    )

    plt.title("Fare Amount Distribution")

    plt.xlabel("Fare Amount")

    plt.ylabel("Frequency")

    plt.show()


    # Passenger Count
    plt.figure(figsize=(8, 5))

    sns.countplot(
        x=df["passenger_count"]
    )

    plt.title("Passenger Count")

    plt.show()


    # Correlation Heatmap
    plt.figure(figsize=(12, 8))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Correlation Heatmap")

    plt.show()


    # Pickup Hour vs Fare
    plt.figure(figsize=(10, 5))

    sns.boxplot(
        x=df["pickup_hour"],
        y=df["fare_amount"]
    )

    plt.title("Pickup Hour vs Fare Amount")

    plt.show()