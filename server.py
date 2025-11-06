# server.py
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Store live bus data
bus_data = {}

@app.route('/update_bus', methods=['POST'])
def update_bus():
    """Receive updates from bus_simulator"""
    data = request.get_json()
    bus_name = data.get('bus_name')

    if bus_name:
        bus_data[bus_name] = {
            "lat": data.get('lat'),
            "lon": data.get('lon'),
            "passengers": data.get('passengers')
        }
        print(f"✅ Updated {bus_name}: {bus_data[bus_name]}")
        return jsonify({"status": "success"}), 200

    return jsonify({"error": "bus_name missing"}), 400


@app.route('/get_buses', methods=['GET'])
def get_buses():
    """Return all live bus data"""
    return jsonify(bus_data)


if __name__ == '__main__':
    app.run(debug=True)
