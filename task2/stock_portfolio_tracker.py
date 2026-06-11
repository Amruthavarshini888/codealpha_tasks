stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 320
}

total = 0

while True:
    stock = input("Enter stock name (or type exit): ").upper()

    if stock == "EXIT":
        break

    if stock in stocks:
        quantity = int(input("Enter quantity: "))

        value = stocks[stock] * quantity
        total += value

        print(f"{stock} Value = ${value}")
    else:
        print("Stock not available")

print("\nTotal Investment Value = $", total)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value = ${total}")

print("Portfolio saved in portfolio.txt")