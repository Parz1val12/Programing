temps = [61, 58, 67, 72, 64, 59, 70]

high = 0

for i in range(len(temps)):
    if temps[i] > high:
        high = temps[i]

print(f"Highest: {high}")