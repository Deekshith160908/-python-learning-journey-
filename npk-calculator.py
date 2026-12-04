# Day 2 - Task 3: MAIN PROJECT
print("=== GreenHorizon NPK Calculator ===")
crop = input("Enter Crop (Corn/Tomato): ")
area = float(input("Enter Area in acres: "))

if crop.lower() == "corn":
    N = 60 * area
    P = 30 * area
    K = 30 * area
else:
    N = 50 * area
    P = 40 * area
    K = 40 * area

print(f"For {crop} on {area} acres:")
print(f"N: {N} kg, P: {P} kg, K: {K} kg")
print(f"Buy Urea: {N * 2.17:.1f} kg")
