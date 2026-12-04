# Calculate the area of a rectangle

def calculate_area(width, height):
    return width * height


# Calculate the perimeter of a rectangle

def calculate_perimeter(width, height):
    return 2 * (width + height)


width = float(input("Width: "))
height = float(input("Height: "))

print(f"Area:      {calculate_area(width, height)}")
print(f"Perimeter: {calculate_perimeter(width, height)}")