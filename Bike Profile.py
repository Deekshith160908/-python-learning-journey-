bike = {
    "name": "Pulsar NS200",
    "owner": "Deekshith",
    "speed": 0,
    "fuel": 75,
    "is_locked": True
}

print("\nTask 3 - BikeGuard:")
print(bike)

bike["speed"] = 55
bike["is_locked"] = False

print("After riding:")
print("Speed:", bike["speed"])
print("Locked?", bike["is_locked"])

if bike["speed"] == 0:
    print("Status: Bike Parked")
elif bike["speed"] < 40:
    print("Status: Bike Moving Slow")
else:
    print("Status: Bike Moving Fast - Alert!")

if bike["fuel"] < 20:
    print("Alert: Low Fuel!")
else:
    print("Fuel OK:", bike["fuel"], "%")
