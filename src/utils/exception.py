from src.utils.logger import logger


class CustomException(Exception):

    def __init__(self, message):
        self.message = message

        # write error message to log file
        logger.error(self.message)

        super().__init__(self.message)

    def __str__(self):
        return self.message