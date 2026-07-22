import os
import yaml
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder


class DataTransformation:

    def __init__(self):

        self.ROOT_DIR = os.path.dirname(
            os.path.dirname(
                os.path.dirname(os.path.abspath(__file__))
            )
        )

        config_path = os.path.join(self.ROOT_DIR, "config", "config.yaml")

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)

        self.processed_data = os.path.join(
            self.ROOT_DIR,
            self.config["data_transformation"]["processed_data"]
        )

        self.transformed_path = os.path.join(
            self.ROOT_DIR,
            self.config["data_transformation"]["transformed_Path"]
        )

        self.preprocessor_path = os.path.join(
            self.ROOT_DIR,
            self.config["data_transformation"]["preprocessor_object_path"]
        )

        os.makedirs(self.transformed_path, exist_ok=True)
        os.makedirs(self.preprocessor_path, exist_ok=True)

    def transform_data(self):

        # Read processed data
        df = pd.read_csv(self.processed_data)

        # Create Average Score
        df["average_score"] = (
            df["math score"] +
            df["reading score"] +
            df["writing score"]
        ) / 3

        # Drop score columns
        df.drop(
            columns=[
                "math score",
                "reading score",
                "writing score"
            ],
            inplace=True
        )

        # Categorical columns
        categorical_columns = [
            "gender",
            "race/ethnicity",
            "parental level of education",
            "lunch",
            "test preparation course"
        ]

        # Preprocessor
        preprocessor = ColumnTransformer(
            transformers=[
                (
                    "cat",
                    OneHotEncoder(handle_unknown="ignore"),
                    categorical_columns
                )
            ],
            remainder="passthrough"
        )

        transformed_array = preprocessor.fit_transform(df)

        feature_names = preprocessor.get_feature_names_out()

        transformed_df = pd.DataFrame(
            transformed_array,
            columns=feature_names
        )

        # Save transformed data
        transformed_df.to_csv(
            os.path.join(
                self.transformed_path,
                "transformed_data.csv"
            ),
            index=False
        )

        # Save preprocessor object
        joblib.dump(
            preprocessor,
            os.path.join(
                self.preprocessor_path,
                "preprocessor.pkl"
            )
        )

        print("Data Transformation Completed")


