from flask import Flask, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)

@app.route("/weather", methods=["GET"])
def get_weather():
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast?latitude=28.46&longitude=77.03&current_weather=true"
    )
    data = response.json()
    return jsonify(data["current_weather"])

# Railway compatible
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
