total = 0

for i in range(1,6):
    total += float(input("Test score: "))

avg = (total / i)

print(f"Average: {avg:.1f}%")