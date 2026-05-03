import logging
import os
import pathlib

logger = logging.getLogger("config_watcher")

def logs(data):
    logger.setLevel(getattr(logging, data["log_level"]))
    logs_directory = pathlib.Path(data["log_file"])
    logs_formatter = logging.Formatter('{"time": "%(asctime)s", "msg": "%(message)s"}')

    ch = logging.StreamHandler()
    ch.setFormatter(logs_formatter)
    os.makedirs(logs_directory.parent, exist_ok=True)
    fh = logging.FileHandler(data["log_file"])
    fh.setFormatter(logs_formatter)

    logger.addHandler(ch)
    logger.addHandler(fh)

    logger.info("Config watcher started.")