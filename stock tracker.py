# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

total_investment = 0
portfolio = {}

print("Simple Stock Tracker")
print("Available stocks:", list(stock_prices.keys()))

while True:
    stock = input("Enter stock name (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    portfolio[stock] = quantity
    investment = stock_prices[stock] * quantity
    total_investment += investment

print("\nYour Portfolio:")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    print(f"{stock} - {quantity} shares - Value: ${value}")

print("\nTotal Investment Value: $", total_investment)

# Save result to file
save = input("Do you want to save result to file? (yes/no): ")

if save.lower() == "yes":
    file = open("portfolio.txt", "w")

    file.write("Stock Portfolio\n")
    file.write("-----------------\n")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        file.write(f"{stock} - {quantity} shares - Value: ${value}\n")

    file.write(f"\nTotal Investment: ${total_investment}")
    file.close()

    print("Portfolio saved to portfolio.txt")