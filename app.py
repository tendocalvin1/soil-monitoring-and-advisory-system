from flask import Flask, render_template, jsonify
import requests
import time

app = Flask(__name__)

# ThingSpeak credentials
THINGSPEAK_API_KEY = "2LGIZPD3OY64B7UY"
CHANNEL_ID = "3188175"

# ThingSpeak request URL for the latest data entry
THINGSPEAK_URL = (
    f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json?"
    f"api_key={THINGSPEAK_API_KEY}&results=1"
)

def safe_value(value):
    """Convert missing or None values to 0."""
    if value is None or value == "" or value == "null":
        return 0
    try:
        return float(value)
    except:
        return 0

def get_soil_data():
    try:
        response = requests.get(THINGSPEAK_URL, timeout=5)
        data = response.json()

        feed = data["feeds"][0]

        soil_data = {
            "N": safe_value(feed.get("field1")),
            "P": safe_value(feed.get("field2")),
            "K": safe_value(feed.get("field3")),
            "pH": safe_value(feed.get("field4")),
            "EC": safe_value(feed.get("field5")),
            "Humidity": safe_value(feed.get("field6")),
            "Temperature": safe_value(feed.get("field7")),
        }

        return soil_data

    except:
        # If anything fails, ALL VALUES = 0
        return {
            "N": 0,
            "P": 0,
            "K": 0,
            "pH": 0,
            "EC": 0,
            "Humidity": 0,
            "Temperature": 0
        }

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/data")
def data():
    soil_data = get_soil_data()
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    return jsonify({"soil_data": soil_data, "timestamp": timestamp})

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
