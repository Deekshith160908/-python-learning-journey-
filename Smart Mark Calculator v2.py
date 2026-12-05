subjects = int(input("How many subjects? "))
total = 0

for i in range(subjects):
    marks = int(input(f"Enter marks for Subject {i+1}: "))
    total = total + marks

percentage = total / subjects

print(f"Total: {total}")
print(f"Percentage: {percentage}%")

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 75:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: Pass")
else:
    print("Grade: Fail")
