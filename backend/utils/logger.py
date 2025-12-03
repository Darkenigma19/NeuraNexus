import logging
import os
from venv import logger 

LOG_DIR = os.path.join(os.path.dirname(__file__),"..","logs")
os.makedirs(LOG_DIR,exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR,"neuranexus.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("NeuraNexusLogger")