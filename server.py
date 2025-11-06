from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Dictionary to store bus data
buses = {}

@app.route('/update_bus', methods=['POST'])
def update_bus():
    data = request.get_json()
    bus_id = data.get('bus_id')
    latitude = data.get('latitude')
    longitude = data.get('longitude')
    passengers = data.get('passengers')

    if bus_id:
        buses[bus_id] = {
            "latitude": latitude,
            "longitude": longitude,
            "passengers": passengers
        }
        return jsonify({"status": "success", "message": f"Bus {bus_id} updated."})
    else:
        return jsonify({"status": "error", "message": "bus_id missing"}), 400


@app.route('/get_buses', methods=['GET'])
def get_buses():
    return jsonify(buses)


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
