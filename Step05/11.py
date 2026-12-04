def bigger(a, b):
    if a >= b:
        return a
    else:
        return b


first = int(input("First number: "))
second = int(input("Second number: "))
print("The bigger number is", bigger(first, second))