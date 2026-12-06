def bike_status(speed):
    if speed == 0:
        return "Bike Parked"
    elif speed < 40:
        return "Bike Moving Slow"
    else:
        return "Bike Moving Fast - Alert!"

print("\nspeed:")
print(bike_status(0))
print(bike_status(25))
print(bike_status(80))
