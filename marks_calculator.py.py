name = input("Enter your name: ")
college_name = input("Enter your college_name: ")
maths = int(input("Enter Maths marks: "))
c_prog = int(input("Enter C programming marks: "))
python = int(input("Enter Python Marks: "))
physics = int(input("Enter Physics Marks: "))

total = maths + c_prog + python + physics
average = total / 4
print(f"\n {name}")
print(f"\nstudying at {college_name}")
print(f"Total Marks: {total}/400")
print(f"Average: {average:.2f}%")

if average >= 85:
    print("Result: DISTINCTION - Future 15 LPA Engineer!")
elif average >= 60:
    print("Result: FIRST CLASS - Good, Keep pushing!")
elif average >= 40:
    print("Result: PASS - Need more practice!")
else:
    print("Result: FAIL - Don't give up, practice daily!")
    
