import logging
import sys
from logging.handlers import QueueHandler, QueueListener
from queue import Queue

from petrova_logger.json_formatter import JsonLogFormatter
from petrova_logger.config import LogConfig


class CustomLogger:
    def __init__(self):
        self.queue = Queue()

        # Base logger
        self.logger = logging.getLogger(LogConfig.SERVICE_NAME)
        self.logger.setLevel(LogConfig.LOG_LEVEL)

        # Queue handler (async-safe)
        queue_handler = QueueHandler(self.queue)
        self.logger.addHandler(queue_handler)

        # Console handler (CloudWatch)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(JsonLogFormatter())

        handlers = [console_handler]

        # Optional file handler
        if LogConfig.ENABLE_FILE_LOGGING:
            file_handler = logging.FileHandler(LogConfig.LOG_FILE_PATH)
            file_handler.setFormatter(JsonLogFormatter())
            handlers.append(file_handler)

        # Listener runs in background thread
        self.listener = QueueListener(self.queue, *handlers)
        self.listener.start()

    def info(self, message: str, **kwargs):
        self.logger.info(message, extra={"custom_fields": kwargs})

    def error(self, message: str, **kwargs):
        self.logger.error(message, extra={"custom_fields": kwargs})

    def debug(self, message: str, **kwargs):
        self.logger.debug(message, extra={"custom_fields": kwargs})


log = CustomLogger()
