# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330,
    "AMZN": 150
}

portfolio = {}
total_investment = 0

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not found! Try again.")
        continue

    qty = int(input("Enter quantity: "))

    portfolio[stock] = portfolio.get(stock, 0) + qty

# Calculate total investment
print("\n=== Portfolio Summary ===")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    investment = price * qty
    total_investment += investment
    print(f"{stock}: {qty} shares × ${price} = ${investment}")

print(f"\nTOTAL INVESTMENT = ${total_investment}")

# Save to file
save = input("\nDo you want to save results to a file? (yes/no): ").lower()

if save == "yes":

    with open("portfolio.txt", "w") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("------------------------\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            f.write(f"{stock}: {qty} × ${price} = ${price * qty}\n")
        f.write(f"\nTotal Investment = ${total_investment}")
    print("📁 Saved to portfolio.txt")

print("\n🎉 Task Completed!")
