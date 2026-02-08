# CodeAlpha - Stock Portfolio Tracker
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 310
}
total_value = 0
print("Available stocks:", list(stock_prices.keys()))
while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        value = stock_prices[stock] * quantity
        total_value += value
        print(stock, "value:", value)
    else:
        print("Stock not available")
print("Total Investment Value:", total_value)
