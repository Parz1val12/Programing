member = input("Club member? (y/n): ")

if member == "y":

    grade = int(input("Grade: "))

    if grade == 12:
            price = 3
    
    else:
            price = 5

else:
    price = 8

print(f"Your price: ${price}")