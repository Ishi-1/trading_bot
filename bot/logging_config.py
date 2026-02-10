import logging
import json
import os
from datetime import datetime

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage()
        }
        return json.dumps(log_record)

handler = logging.FileHandler(f"{LOG_DIR}/bot.log")
handler.setFormatter(JsonFormatter())

logger = logging.getLogger("trading_bot")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

