total = 0

add = int(input("Enter a number (0 to stop): "))

total += add

nums = 0

while add != 0:
    add = int(input("Enter a number (0 to stop): "))
    total += add
    nums += 1

print(f"You entered {nums} numbers.")
print(f"The total is {total}")