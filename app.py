import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# API KEY oculta en backend
ORS_API_KEY = os.getenv("ORS_API_KEY", "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6Ijk4MTE0ZTI5MzBhNzRmOThiMzRlZDA3YzhmYzM4ZjA3IiwiaCI6Im11cm11cjY0In0=")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_eta", methods=["POST"])
def get_eta():
    data = request.json
    start = data["start"]
    end = data["end"]
    truck_type = data["truck_type"]
    route_type = data["route_type"]
    max_speed = data["max_speed"]
    avoid_ferries = data["avoid_ferries"]
    avoid_tolls = data["avoid_tolls"]
    traffic = data["traffic"]

    # Construcción del body para la API
    body = {
        "coordinates": [
            [start[1], start[0]],
            [end[1], end[0]]
        ],
        "preference": route_type,
        "units": "mi",
        "language": "en",
        "options": {
            "avoid_features": []
        },
        "maximum_speed": max_speed,
        "traffic": traffic
    }
    if avoid_ferries:
        body["options"]["avoid_features"].append("ferries")
    if avoid_tolls == "all":
        body["options"]["avoid_features"].append("tollways")
    # Si en el futuro quieres lógica para "delay", aquí se puede agregar

    url = f"https://api.openrouteservice.org/v2/directions/{truck_type}/geojson"
    headers = {"Authorization": ORS_API_KEY}
    response = requests.post(url, json=body, headers=headers)
    if response.ok:
        route = response.json()
        summary = route["features"][0]["properties"]["summary"]
        eta_hours = int(summary["duration"] // 3600)
        eta_minutes = int((summary["duration"] % 3600) // 60)
        return jsonify({
            "distance": summary["distance"],
            "duration": summary["duration"],
            "eta": f"{eta_hours}h {eta_minutes}m",
            "geojson": route
        })
    else:
        return jsonify({"error": response.text}), 400

if __name__ == "__main__":
    app.run(debug=True)