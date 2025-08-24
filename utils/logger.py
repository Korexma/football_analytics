# logger.py

import logging
import os
from datetime import datetime

# -------------------------
# 1. Generate timestamp
# -------------------------
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# -------------------------
# 2. Ensure logs/ folder exists
# -------------------------
log_folder = "logs"
os.makedirs(log_folder, exist_ok=True)

# -------------------------
# 3. Build the log filename
# -------------------------
log_filename = f"migration_{timestamp}.log"
log_file_path = os.path.join(log_folder, log_filename)

# -------------------------
# 4. Configure logging
# -------------------------
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s — %(levelname)s — %(name)s — %(message)s",
    handlers=[
        logging.FileHandler(log_file_path, mode='a', encoding='utf-8'),  # Write to timestamped file
        logging.StreamHandler()  # Show in terminal
    ]
)

# ------------------------------------------------
# 5. Factory function to return logger per module
# ------------------------------------------------
def get_logger(name=None):
    """
    Returns a logger instance for a give module name.
    This allows different modules to have their own loggers.
    Defaults to __name__ if none is provided.
    """
    return logging.getLogger(name or __name__)
