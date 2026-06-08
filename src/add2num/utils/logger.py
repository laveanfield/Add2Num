import logging
import sys

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)

    if not logger.handlers:
        formatter = logging.Formatter(
            fmt = "%(asctime)s %(levelname)-8s %(name)s - %(message)s",
            datefmt = "%Y-%m-%d %H:%M:%S"
        )

        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(formatter)

        file_handler = logging.FileHandler("add2num.log", encoding="utf-8")
        file_handler.setFormatter(formatter)

        logger.addHandler(handler)
        logger.addHandler(file_handler)
        logger.setLevel(logging.DEBUG)

    return logger