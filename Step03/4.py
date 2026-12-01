score = float(input("Score: "))

if score < 60:
    print("F")

elif 60 <= score <= 69:
    print("D")

elif 70 <= score <= 79:
    print("C")

elif 80 <= score <= 89:
    print("B")

elif score >= 90:
    print("A")