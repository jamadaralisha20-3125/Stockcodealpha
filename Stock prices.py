# Stock prices (hardcoded)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 300
}

total_investment = 0

print("📊 Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    
    if stock == "DONE":
        break
    
    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock}: "))
        price = stock_prices[stock]
        investment = price * quantity
        total_investment += investment
        
        print(f"✅ {stock} added! Investment: {investment}")
    else:
        print("❌ Stock not found!")

print("\n💰 Total Investment Value:", total_investment)

# Optional: save to file
with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment: {total_investment}")

print("📁 Data saved to portfolio.txt")