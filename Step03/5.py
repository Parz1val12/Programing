check = 0

age = int(input("Age: "))

permit = input("Do you gave a permit? (y/n): ")

if age >= 16:
    check += 1

if permit == "y":
    check += 1

if check == 2:
    print("You can drive")

else:
    print("You can't drive")