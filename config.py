import os

class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "PredictionV2@2026"
    )

    DEBUG = True

    HOST = "0.0.0.0"

    PORT = 5000

    REFRESH_TIME = 3

    API_TIMEOUT = 10

    HISTORY_LIMIT = 20

    DATABASE = "prediction.db"
