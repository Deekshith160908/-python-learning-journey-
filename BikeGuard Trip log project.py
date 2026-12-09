trips = [
    {"bike": "Pulsar NS200", "speed": 25, "distance": 10},
    {"bike": "Pulsar NS200", "speed": 55, "distance": 20},
    {"bike": "Pulsar NS200", "speed": 0, "distance": 0},
]

with open("bikeguard_log.txt", "w") as f:
    f.write("--- BikeGuard Trip Log ---\n")
    total_distance = 0
    for trip in trips:
        f.write(f"Bike: {trip['bike']} | Speed: {trip['speed']} | Distance: {trip['distance']} km\n")
        total_distance = total_distance + trip['distance']

    f.write(f"Total Distance Today: {total_distance} km\n")

with open("bikeguard_log.txt", "r") as f:
    print(f.read())

print("Log saved! Check bikeguard_log.txt file in your folder.")
