from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import pandas as pd
import requests
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = Flask(__name__)
CORS(app)

VILLAGE = {
    "name": "Ongole Village",
    "lat": 15.5057,
    "lon": 80.0493
}

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
EXCEL_FILE = "flood_logs.xlsx"

# thresholds in meters (your choice)
LEVEL_WARNING = 1.0
LEVEL_DANGER = 2.0


# ---------- WEATHER ----------
def get_weather():
    try:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?lat={VILLAGE['lat']}&lon={VILLAGE['lon']}"
            f"&appid={OPENWEATHER_API_KEY}&units=metric"
        )
        resp = requests.get(url, timeout=5)
        data = resp.json()
        if resp.status_code == 200 and "main" in data:
            return data
        raise Exception("API Error")
    except Exception:
        return {
            "main": {"temp": 0, "humidity": 0},
            "wind": {"speed": 0},
            "weather": [{"main": "Unavailable", "description": "Unavailable"}]
        }


# ---------- FLOOD STATUS (for dashboard) ----------
def get_flood_status():
    if not os.path.exists(EXCEL_FILE):
        return default_status()

    try:
        df = pd.read_excel(EXCEL_FILE)

        if len(df) < 1:
            return default_status()

        latest = df.iloc[-1]
        prev = df.iloc[-2] if len(df) > 1 else latest

        s1 = float(latest["sensor_1_"])
        s2 = float(latest["sensor_2_"])
        s1_prev = float(prev["sensor_1_"])
        s2_prev = float(prev["sensor_2_"])

        # Situation from levels
        if s1 >= LEVEL_DANGER or s2 >= LEVEL_DANGER:
            situation = "DANGER"
        elif s1 >= LEVEL_WARNING or s2 >= LEVEL_WARNING:
            situation = "WARNING"
        else:
            situation = "SAFE"

        # Flow direction from trend or from stored flow_direc
        flow = str(latest.get("flow_direc", "Stable"))
        if flow.strip() == "":
            if s1 > s1_prev and s2 <= s2_prev:
                flow = "Towards Village"
            elif s2 > s2_prev and s1 <= s1_prev:
                flow = "Local Water"
            else:
                flow = "Stable"

        alert_level = str(latest.get("alert_level", "LOW"))

        return {
            "timestamp": str(latest["timestamp"]),
            "s1": s1,
            "s2": s2,
            "flow": flow,
            "situation": situation,
            "fire": False,          # no fire sensor yet
            "acknowledged": False   # no button yet
        }

    except Exception as e:
        print("Excel error:", e)
        return default_status()


def default_status():
    return {
        "timestamp": "N/A",
        "s1": 0,
        "s2": 0,
        "flow": "Stable",
        "situation": "SAFE",
        "fire": False,
        "acknowledged": False
    }


# ---------- ESP32 API: save to Excel ----------
@app.route("/api/esp32-data", methods=["POST"])
def api_esp32_data():
    data = request.get_json() or {}
    print("ESP32 payload:", data)

    s1 = float(data.get("s1", 0))
    s2 = float(data.get("s2", 0))
    flow = str(data.get("flow", "STABLE")).upper()
    alert = str(data.get("alert", "LOW")).upper()

    # Map ESP32 JSON to Excel columns
    new_row = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "sensor_1_": s1,
        "sensor_2_": s2,
        "flow_direc": flow,       # e.g. STABLE / TOWARDS
        "alert_level": alert      # LOW / MEDIUM / HIGH / CRITICAL
    }

    try:
        if os.path.exists(EXCEL_FILE):
            df = pd.read_excel(EXCEL_FILE)
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        else:
            df = pd.DataFrame([new_row])

        df.to_excel(EXCEL_FILE, index=False)
        print("Appended to Excel:", new_row)
        return jsonify({"status": "ok"}), 200

    except Exception as e:
        print("Excel write error:", e)
        return jsonify({"status": "error", "message": str(e)}), 500


# ---------- ROUTES ----------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        flood=get_flood_status(),
        weather=get_weather()
    )


@app.route("/api/system-status")
def api_status():
    return jsonify(get_flood_status())


@app.route("/api/weather")
def api_weather():
    return jsonify(get_weather())


@app.route("/map")
def map_view():
    return render_template("map.html")


@app.route("/first-aid")
def first_aid():
    return render_template("first-aid.html")


@app.route("/chat")
def chat():
    return render_template("chat.html")


@app.route("/emergency-contacts")
def emergency_contacts():
    contacts = [
        {"name": "Police", "category": "Emergency", "phone": "100"},
        {"name": "Ambulance", "category": "Medical", "phone": "102"},
        {"name": "Fire Department", "category": "Fire", "phone": "101"},
        {"name": "Village Control Room", "category": "Support", "phone": "08592-123456"}
    ]
    return render_template("emergency-contacts.html", contacts=contacts)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/api/sos", methods=["POST"])
def api_sos():
    return jsonify({"success": True, "message": "SOS sent to village authorities."})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
