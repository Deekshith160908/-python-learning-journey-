garage = []

def save_log(text):
    with open("bikeguard_log.txt", "a") as f:
        f.write(text + "\n")

def add_bike():
    name = input("Enter bike name: ")
    owner = input("Enter owner name: ")
    bike = {"name": name, "owner": owner, "speed": 0, "fuel": 100}
    garage.append(bike)
    print(f"{name} added to garage!")
    save_log(f"Added Bike: {name} | Owner: {owner}")

def view_bikes():
    print("\n--- My Garage ---")
    if len(garage) == 0:
        print("Garage is empty! Add a bike first.")
    else:
        for bike in garage:
            print(f"- {bike['name']} | Owner: {bike['owner']} | Fuel: {bike['fuel']}% | Speed: {bike['speed']}")

def log_trip():
    if len(garage) == 0:
        print("No bikes! Add a bike first.")
        return

    view_bikes()
    name = input("Which bike did you ride? ")
    speed = int(input("Enter speed: "))
    distance = int(input("Enter distance in km: "))

    for bike in garage:
        if bike["name"].lower() == name.lower():
            bike["speed"] = speed
            bike["fuel"] = bike["fuel"] - 5
            print(f"Trip logged! {name} - {speed} km/h - {distance} km")

            if speed > 60:
                print("ALERT: Over Speeding!")
            if bike["fuel"] < 20:
                print("ALERT: Low Fuel!")

            save_log(f"Trip: {name} | Speed: {speed} | Distance: {distance} km | Fuel Left: {bike['fuel']}%")
            return

    print("Bike not found!")
    
def view_log():
    print("\n--- Trip Log ---")
    try:
        with open("bikeguard_log.txt", "r") as f:
            print(f.read())
    except:
        print("No log yet. Log a trip first.")

print("Welcome to BikeGuard App")

while True:
    print("\n1. Add Bike")
    print("2. View Bikes")
    print("3. Log Trip")
    print("4. View Trip Log")
    print("5. Exit")

    choice = input("Choose 1-5: ")

    if choice == "1":
        add_bike()
    elif choice == "2":
        view_bikes()
    elif choice == "3":
        log_trip()
    elif choice == "4":
        view_log()
    elif choice == "5":
        print("Thanks for using BikeGuard! Ride Safe.")
        break
    else:
        print("Wrong choice, try 1-5")
