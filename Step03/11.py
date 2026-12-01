late = int(input("Days late: "))

fee = late * 0.25

if fee > 5:
    fee = 5

print(f"Late fee: ${fee:.2f}")