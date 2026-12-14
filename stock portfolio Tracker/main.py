
import csv
from datetime import datetime

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Store portfolio details
portfolio = []

print("=" * 45)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 45)

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Get user input
while True:
    stock_name = input(
        "\nEnter stock name (or 'done' to finish): "
    ).strip().upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    # Calculate investment
    price = stock_prices[stock_name]
    total = price * quantity

    # Save details in list
    portfolio.append({
        "Stock": stock_name,
        "Quantity": quantity,
        "Price": price,
        "Investment": total
    })

    print(f"{stock_name} added successfully!")
    print(f"Investment: ${total:.2f}")

# Display portfolio summary
if portfolio:

    print("\n" + "=" * 60)
    print("              PORTFOLIO SUMMARY")
    print("=" * 60)

    grand_total = 0

    print(f"{'Stock':<12}{'Quantity':<12}"
          f"{'Price':<12}{'Investment':<15}")

    print("-" * 60)

    for item in portfolio:
        print(
            f"{item['Stock']:<12}"
            f"{item['Quantity']:<12}"
            f"${item['Price']:<11.2f}"
            f"${item['Investment']:.2f}"
        )

        grand_total += item["Investment"]

    print("-" * 60)
    print(f"Total Investment: ${grand_total:.2f}")

    # Save portfolio to CSV
    choice = input(
        "\nDo you want to save the portfolio? (yes/no): "
    ).strip().lower()

    if choice == "yes":

        with open("portfolio.csv", "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "Stock",
                    "Quantity",
                    "Price",
                    "Investment"
                ]
            )

            writer.writeheader()
            writer.writerows(portfolio)

        print("\nPortfolio saved successfully!")
        print("File name: portfolio.csv")

    else:
        print("\nPortfolio was not saved.")

else:
    print("\nNo stocks were added.")

print("\nThank you for using Stock Portfolio Tracker!")
