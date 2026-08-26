# TASK 2: Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0

print("===== Stock Portfolio Tracker =====")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}")
    else:
        print("Stock not available in the list.")

print("\n===== Portfolio Summary =====")
print(f"Total Investment Value: ${total_investment}")

# Optional: Save result to a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("=======================\n")
    file.write(f"Total Investment Value: ${total_investment}\n")

print("Portfolio summary saved to portfolio.txt")