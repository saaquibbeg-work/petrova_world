import json
import logging
from datetime import datetime
from petrova_logger.context import get_request_id


class JsonLogFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord):

        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "service": record.name,
            "message": record.getMessage(),
            "request_id": get_request_id(),
        }

        # Custom fields
        if hasattr(record, "custom_fields"):
            log_data.update(record.custom_fields)

        return json.dumps(log_data)
