import logging
import os


class LogGenerator:

    @staticmethod
    def get_logger():

        logger = logging.getLogger()

        if logger.hasHandlers():
            return logger

        os.makedirs("logs", exist_ok=True)

        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        file_handler = logging.FileHandler(
            "logs/Automation.log"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

        return logger