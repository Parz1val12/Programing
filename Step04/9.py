num = 1

while num != 0:
    num = float(input("Enter a number (0 to stop): "))

    if num > 0:
        print("Positive")

    elif num < 0:
        print("Negative")

print("All done.")