scores = [88, 64, 92, 71, 55, 79, 100]

total = 0

for i in range(len(scores)):
    if scores[i] >= 70:
        total += 1

print(f"{total} of 7 scores are passing.")