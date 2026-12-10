temps = [61, 58, 67, 72, 64, 59, 70]

low = 1000

for i in range(len(temps)):
    if temps[i] < low:
        low = temps[i]
        day = i + 1

print(f"Lowest: {low} on day {day}")