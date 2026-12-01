total = 0

price = float(input("Enter the price: "))

wrap = input("Gift wrap? (y/n): ")

if price < 50:
    total += 5.99

if wrap == "y":
    total += 3

total += price

print(f"Final total: ${total:.2f}")