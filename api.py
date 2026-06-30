import time
import requests
from config import Config

API_URL = "https://draw.ar-lottery01.com/WinGo/WinGo_30S/GetHistoryIssuePage.json?ts={}"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://hgnice.biz"
}


class LiveAPI:

    def __init__(self):
        self.timeout = Config.API_TIMEOUT

    def get_history(self):

        try:

            url = API_URL.format(int(time.time() * 1000))

            response = requests.get(
                url,
                headers=HEADERS,
                timeout=self.timeout
            )

            response.raise_for_status()

            data = response.json()

            if "data" not in data:
                return None

            return data["data"]["list"]

        except Exception as e:

            print("API Error:", e)
            return None

    def latest(self):

        history = self.get_history()

        if not history:
            return None

        return history[0]
