total = 0

add = int(input("Enter a number (0 to stop): "))

total += add

while add != 0:
    add = int(input("Enter a number (0 to stop): "))
    total += add

print(f"The total is {total}")