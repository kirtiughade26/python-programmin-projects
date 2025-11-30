# 1. Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 320,
    "GOOG": 140,
    "AMZN": 135
}

# 2. Ask user for input
print("=== Simple Stock Tracker ===")
print("Available stocks:", ", ".join(stock_prices.keys()))

portfolio = {}
total_investment = 0

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("❌ Stock not found in list. Try again.")
        continue

    try:
        qty = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    # 3. Calculate investment for this stock
    investment = stock_prices[stock] * qty
    portfolio[stock] = portfolio.get(stock, 0) + qty
    total_investment += investment

    print(f"✅ Added {qty} shares of {stock}. Value = ${investment}")

# 4. Display results
print("\n=== Portfolio Summary ===")
for stock, qty in portfolio.items():
    print(f"{stock}: {qty} shares @ ${stock_prices[stock]} each = ${stock_prices[stock] * qty}")

print("\nTotal Investment Value = $", total_investment)

# 5. Optional: Save to file
save = input("\nDo you want to save results to a file? (y/n): ").lower()
if save == "y":
    with open("portfolio.txt", "w") as f:
        f.write("=== Portfolio Summary ===\n")
        for stock, qty in portfolio.items():
            f.write(f"{stock}: {qty} shares @ ${stock_prices[stock]} each = ${stock_prices[stock] * qty}\n")
        f.write(f"\nTotal Investment Value = ${total_investment}\n")
    print("📂 Results saved to portfolio.txt")