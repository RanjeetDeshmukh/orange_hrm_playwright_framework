#implementing logger that will log each & every test step
import logging
from pathlib import Path
from datetime import datetime
#get yourself a logger
logger = logging.getLogger("OrangeHRMAutomation")
#set the loggin level
logger.setLevel(logging.INFO)
#get the handler to set where to show logs
#StreamHandler  -> terminal
if not logger.handlers:
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    #create formatter
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

    #attach formatter to handler
    console_handler.setFormatter(formatter)
    #attach handler to logger
    logger.addHandler(console_handler)

    PARENT_DIR = Path(__file__).parent.parent
    LOGS_DIR = PARENT_DIR/"logs"
    LOGS_DIR.mkdir(exist_ok=True)

    current = datetime.now()
    date_time_format = current.strftime("%Y-%m-%d_%H-%M-%S")

    file_handler = logging.FileHandler(f"{LOGS_DIR}/automation_{date_time_format}.log")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
