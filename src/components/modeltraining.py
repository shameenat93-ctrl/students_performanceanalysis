import os
import yaml
import joblib
import pandas as pd

from sklearn.linear_model import LinearRegression


class ModelTraining:

    def __init__(self):

        # Project root
        self.ROOT_DIR = os.path.dirname(
            os.path.dirname(
                os.path.dirname(os.path.abspath(__file__))
            )
        )

        # Load config
        config_path = os.path.join(
            self.ROOT_DIR,
            "config",
            "config.yaml"
        )

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)


        # Paths
        self.transformed_data = os.path.join(
            self.ROOT_DIR,
            self.config["model_training"]["transformed_data"]
        )

        self.model_path = os.path.join(
            self.ROOT_DIR,
            self.config["model_training"]["model_path"]
        )

        os.makedirs(self.model_path, exist_ok=True)


    def train_model(self):

        # Load transformed data
        df = pd.read_csv(self.transformed_data)

        print("Data loaded")
        print(df.head())


        # Split features and target
        X = df.drop(
            columns=["remainder__average_score"]
        )

        y = df["remainder__average_score"]


        # Create Linear Regression model
        model = LinearRegression()


        # Train model
        model.fit(X, y)


        # Save model
        model_file = os.path.join(
            self.model_path,
            "linear_regression_model.pkl"
        )

        joblib.dump(model, model_file)


        print("Linear Regression training completed")
        print(f"Model saved at: {model_file}")


    def run(self):
        self.train_model()



