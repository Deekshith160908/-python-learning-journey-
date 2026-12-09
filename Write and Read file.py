print("\nTask 2:")
bikes = ["Pulsar NS200", "KTM Duke", "Bullet"]

with open("my_bikes.txt", "w") as f:
    for bike in bikes:
        f.write(bike + "\n")
        
with open("my_bikes.txt", "r") as f:
    print("Bikes from file:")
    print(f.read())
