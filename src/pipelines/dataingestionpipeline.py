from src.components.dataingestion import DataIngestion
from src.utils.logger import logger
if __name__ == "__main__":

    try:

        ingestion = DataIngestion()

        ingestion.download_file()

        ingestion.extract_zip_file()

        logger.info(
            "Data ingestion completed successfully"
        )

    except Exception as e:

        logger.error(e)