garage = ["Pulsar NS200", "Apache RTR", "KTM Duke"]
print("\nbike_garage:")
garage.append("Royal Enfield Bullet")
garage.remove("Apache RTR")
print("Total bikes:", len(garage))
for bike in garage:
    print("- ",bike)
