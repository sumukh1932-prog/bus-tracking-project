# bus_simulator.py
import requests
import time
import random

# Define bus routes with starting coordinates
buses = {
    "Chembur → Colaba": {"lat": 19.0625, "lon": 72.8968, "passengers": random.randint(20, 60)},
    "Dadar → Andheri": {"lat": 19.0180, "lon": 72.8430, "passengers": random.randint(10, 50)},
    "Borivali → Bandra": {"lat": 19.2289, "lon": 72.8567, "passengers": random.randint(15, 55)},
}

def update_bus_location(bus_data):
    """Move bus slightly (simulate real movement)"""
    bus_data["lat"] += random.uniform(-0.002, 0.002)
    bus_data["lon"] += random.uniform(-0.002, 0.002)
    return bus_data

def update_passenger_count(bus_data):
    """Occasionally change passenger count"""
    change = random.choice([-3, -2, -1, 0, 0, 0, 1, 2, 3])  # small random change
    bus_data["passengers"] = max(0, bus_data["passengers"] + change)
    return bus_data

counter = 0

while True:
    for name, data in buses.items():
        # Update location every loop
        data = update_bus_location(data)

        # Update passenger count only every few cycles
        if counter % random.randint(4, 8) == 0:
            data = update_passenger_count(data)

        # Send update to server
        try:
            requests.post("http://127.0.0.1:5000/update_bus", json={
                "bus_name": name,
                "lat": data["lat"],
                "lon": data["lon"],
                "passengers": data["passengers"]
            })
            print(f"Updated {name}: {data}")
        except Exception as e:
            print(f"Error sending data for {name}: {e}")

    counter += 1
    time.sleep(3)  # every 3 seconds update
