from flask import Flask, render_template, jsonify
import time

from api import LiveAPI
from database import initialize_database

app = Flask(__name__)

initialize_database()

api = LiveAPI()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/live")
def live():

    latest = api.latest()

    if latest is None:
        return jsonify({
            "success": False,
            "message": "API unavailable"
        })

    history_data = api.get_history() or []

    history = []

    for item in history_data[:20]:
        history.append({
            "period": item.get("issueNumber", ""),
            "number": item.get("number", "")
        })

    return jsonify({
        "success": True,
        "period": latest.get("issueNumber", ""),
        "number": latest.get("number", ""),
        "history": history
    })


@app.route("/api/timer")
def timer():

    remaining = 30 - (int(time.time()) % 30)

    return jsonify({
        "seconds": remaining
    })


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
