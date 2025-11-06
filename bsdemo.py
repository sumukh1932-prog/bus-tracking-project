import requests
import time
import random
from geopy.distance import geodesic

UPDATE_INTERVAL = 2  # seconds per simulation step
BUS_SPEED_KMH = 25   # realistic speed

# Routes
routes = {
    "Chembur → Colaba": {
        "route": [
            [19.0625, 72.8968], [19.0570, 72.8850], [19.0500, 72.8800],
            [19.0400, 72.8750], [19.0330, 72.8710], [19.0280, 72.8670]
        ],
        "passengers": random.randint(20, 60),
        "segment_index": 0,
        "lat": 19.0625,
        "lon": 72.8968
    },
    "Dadar → Andheri": {
        "route": [
            [19.0180, 72.8430], [19.0200, 72.8500], [19.0250, 72.8600],
            [19.0300, 72.8700], [19.0350, 72.8750]
        ],
        "passengers": random.randint(10, 50),
        "segment_index": 0,
        "lat": 19.0180,
        "lon": 72.8430
    },
    "Borivali → Bandra": {
        "route": [
            [19.2289, 72.8567], [19.2200, 72.8500], [19.2100, 72.8450],
            [19.2000, 72.8400], [19.1800, 72.8350]
        ],
        "passengers": random.randint(15, 55),
        "segment_index": 0,
        "lat": 19.2289,
        "lon": 72.8567
    }
}

def move_bus(bus):
    route = bus["route"]
    idx = bus["segment_index"]
    start = (bus["lat"], bus["lon"])
    end = route[(idx + 1) % len(route)]

    # Calculate distance and move fraction based on speed
    distance_km = geodesic(start, end).km
    distance_per_step = BUS_SPEED_KMH * (UPDATE_INTERVAL / 3600)  # km per step
    fraction = min(1, distance_per_step / distance_km)

    new_lat = start[0] + fraction * (end[0] - start[0])
    new_lon = start[1] + fraction * (end[1] - start[1])

    bus["lat"] = new_lat
    bus["lon"] = new_lon

    # If reached end of segment, move to next
    if fraction >= 1:
        bus["segment_index"] = (idx + 1) % len(route)

    return bus

counter = 0
while True:
    for name, bus in routes.items():
        bus = move_bus(bus)

        # Random passenger updates
        if counter % random.randint(4, 8) == 0:
            change = random.choice([-3, -2, -1, 0, 0, 0, 1, 2, 3])
            bus["passengers"] = max(0, bus["passengers"] + change)

        # Send data to server
        try:
            requests.post("http://127.0.0.1:5000/update_bus", json={
                "bus_name": name,
                "lat": bus["lat"],
                "lon": bus["lon"],
                "passengers": bus["passengers"]
            })
        except Exception as e:
            print(f"Error sending {name}: {e}")

    counter += 1
    time.sleep(UPDATE_INTERVAL)
