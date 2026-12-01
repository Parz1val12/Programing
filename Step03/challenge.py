# Gym Day Pass
# Input: customer name, age, day, and towel choice
# Processing: validate age, determine pass and calculate charges
# Output: pass details or an age error

CHILD_PRICE = 4.00
STUDENT_PRICE = 6.00
ADULT_PRICE = 9.00
WEEKEND_CHARGE = 2.00
TOWEL_PRICE = 1.50

name = input("Name: ")
age = int(input("Age: "))
day = input("Day of the week: ")
towel = input("Rent a towel? (y/n): ")

if age < 5 or age > 100:
    print("Error: age must be 5 to 100.")
else:
    if age < 13:
        pass_type = "Child"
        base_price = CHILD_PRICE
    elif age <= 18:
        pass_type = "Student"
        base_price = STUDENT_PRICE
    else:
        pass_type = "Adult"
        base_price = ADULT_PRICE

    total = base_price

    print(f"--- Day Pass for {name} ---")
    print(f"Pass type:  {pass_type}")
    print(f"Base price: ${base_price:.2f}")

    if day.lower() == "saturday" or day.lower() == "sunday":
        print(f"Weekend:    ${WEEKEND_CHARGE:.2f}")
        total += WEEKEND_CHARGE

    if towel.lower() == "y":
        print(f"Towel:      ${TOWEL_PRICE:.2f}")
        total += TOWEL_PRICE

    print(f"Total:      ${total:.2f}")