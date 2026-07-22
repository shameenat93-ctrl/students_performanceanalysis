from pathlib import Path
import zipfile
import yaml
from kaggle.api.kaggle_api_extended import KaggleApi

from src.utils.logger import logger
from src.utils.exception import CustomException


class DataIngestion:

    def __init__(self):

        try:
            # project root directory
            self.root_path = Path(__file__).resolve().parents[2]

            # config path
            config_path = self.root_path / "config" / "config.yaml"

            with open(config_path, "r") as file:
                config = yaml.safe_load(file)

            data_config = config["data_ingestion"]

            self.root_dir = self.root_path / data_config["root_dir"]
            self.dataset_name = data_config["dataset_name"]
            self.local_data_file = self.root_path / data_config["local_data_file"]
            self.unzip_dir = self.root_path / data_config["unzip_dir"]


            self.root_dir.mkdir(
                parents=True,
                exist_ok=True
            )

            self.unzip_dir.mkdir(
                parents=True,
                exist_ok=True
            )

            logger.info("Data ingestion configuration loaded")

        except Exception as e:
            raise CustomException(e)


    def download_file(self):
        """
        Download dataset from Kaggle
        """

        try:
            logger.info("Starting Kaggle dataset download")

            api = KaggleApi()
            api.authenticate()

            api.dataset_download_files(
                dataset=self.dataset_name,
                path=self.root_dir,
                unzip=False
            )


            # Find downloaded zip file
            zip_files = list(self.root_dir.glob("*.zip"))

            if not zip_files:
                raise FileNotFoundError(
                    "Kaggle zip file not found"
                )


            downloaded_zip = zip_files[0]


            downloaded_zip.rename(
                self.local_data_file
            )


            logger.info(
                f"Dataset downloaded: {self.local_data_file}"
            )


        except Exception as e:
            raise CustomException(e)



    def extract_zip_file(self):
        """
        Extract zip file
        """

        try:

            logger.info("Extracting dataset")

            with zipfile.ZipFile(
                self.local_data_file,
                "r"
            ) as zip_ref:

                zip_ref.extractall(
                    self.unzip_dir
                )


            logger.info(
                f"Dataset extracted to {self.unzip_dir}"
            )


        except Exception as e:
            raise CustomException(e)



