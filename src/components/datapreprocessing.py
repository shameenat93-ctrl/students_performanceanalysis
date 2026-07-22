import os
import yaml
import pandas as pd


class DataPreprocessing:

    def __init__(self):
        # Project root
        self.ROOT_DIR = os.path.dirname( os.path.dirname( os.path.dirname(os.path.abspath(__file__)) ))

        # Load config.yaml
        config_path = os.path.join(self.ROOT_DIR, "config","config.yaml")

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)

        # Paths from config
        self.raw_folder = os.path.join(
            self.ROOT_DIR,
            self.config["data_preprocessing"]["raw_data"]
        )

        self.processed_folder = os.path.join(
            self.ROOT_DIR,
            self.config["data_preprocessing"]["processed_path"]
        )

        os.makedirs(self.processed_folder, exist_ok=True)

    def load_data(self):
        csv_path = os.path.join(
        self.ROOT_DIR,
        self.config["data_preprocessing"]["raw_data"])

        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"{csv_path} not found.")

        df = pd.read_csv(csv_path)

        print("Raw data loaded")
        print(df.head())

        return df

    def preprocess_data(self, df):
        """Perform basic preprocessing."""

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Remove missing values
        df = df.dropna()

        # Remove spaces from column names
        df.columns = [col.strip() for col in df.columns]

        print("Preprocessing completed")

        return df

    def save_data(self, df):
        """Save the processed data."""

        processed_file = os.path.join(
            self.processed_folder,
            "processed_data.csv"
        )

        df.to_csv(processed_file, index=False)

        print(f"Processed data saved at: {processed_file}")

    def run(self):
        """Run the complete preprocessing pipeline."""

        df = self.load_data()
        df = self.preprocess_data(df)
        self.save_data(df)


