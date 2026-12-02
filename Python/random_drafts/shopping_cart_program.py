#Shopping cart program

foods = []
prices = []

while True:
    food = input("Enter the food you like (q to quit): ")
    if food[0].lower() == "q":
        break

    price = float(input(f"Enter the price of {food}: ₱"))

    foods.append(food)
    prices.append(price)
    print()
print()

print("----- YOUR CART -----")
for food, price in zip(foods, prices):
    print(f"{food.capitalize():9}: ₱{price:,}")

print("---------------------")
print(f"{"Total":9}: ₱{sum(prices):,}")