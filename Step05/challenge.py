PIZZA_PRICE = 11.99

TAX_RATE = 0.0675

def get_pizza_count():
    i = input("How many pizzas? (1-10): ")
    while i < 1 or i > 10:
        i = 