import os


class LogConfig:
    SERVICE_NAME = os.getenv("SERVICE_NAME", "fastapi-service")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Local file logging
    ENABLE_FILE_LOGGING = os.getenv("ENABLE_FILE_LOGGING", "false").lower() == "true"
    LOG_FILE_PATH = os.getenv("LOG_FILE_PATH", "app.log")
