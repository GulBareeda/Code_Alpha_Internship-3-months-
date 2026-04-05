prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140
}

total = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("\nEnter stock name (or 'q' to quit): ").upper()

    if stock == "Q":
        break

    if stock in prices:
        quantity = int(input("Enter quantity: "))
        cost = prices[stock] * quantity
        total = total + cost

        print("Added:", stock)
        print("Cost:", cost)
    else:
        print("Stock not found")

print("\n Total Investment:", total)
print("Program ended")