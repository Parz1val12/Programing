def average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


quiz_scores = [8, 9]
test_scores = [80, 90]

print("Quiz average:", average(quiz_scores))
print("Test average:", average(test_scores))