
import csv
import yfinance as yf


# ------------------------------------------
# 1. INPUT VALIDATION
# ------------------------------------------

def get_positive_float(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Please enter a number greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Please enter a whole number greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a valid whole number.")


# ------------------------------------------
# 2. FETCH LATEST AVAILABLE STOCK PRICE
# ------------------------------------------

def get_stock_price(ticker):
    try:
        stock = yf.Ticker(ticker)

        history = stock.history(
            period="5d",
            interval="1d",
            auto_adjust=False
        )

        if history.empty:
            return None

        prices = history["Close"].dropna()

        if prices.empty:
            return None

        return float(prices.iloc[-1])

    except Exception as error:
        print("Unable to retrieve price for", ticker)
        print("Reason:", error)
        return None


# ------------------------------------------
# 3. SAVE RESULTS TO CSV FILE
# ------------------------------------------

def save_to_csv(results):

    filename = "portfolio_summary.csv"

    fieldnames = [
        "Stock Symbol",
        "Buy Price",
        "Quantity",
        "Invested Amount",
        "Latest Available Price",
        "Current Value",
        "Profit/Loss",
        "Profit/Loss (%)",
        "Status"
    ]

    try:
        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(results)

        print("\nPortfolio report saved as:", filename)

    except OSError as error:
        print("\nUnable to save CSV file:", error)


# ------------------------------------------
# 4. MAIN PORTFOLIO TRACKER
# ------------------------------------------

def main():

    print("\n" + "=" * 88)
    print("                         STOCK PORTFOLIO TRACKER")
    print("=" * 88)

    # Dictionary to store portfolio positions
    portfolio = {}

    number_of_stocks = get_positive_integer(
        "\nHow many different stocks do you want to enter? "
    )

    # --------------------------------------
    # ENTER STOCK DETAILS
    # --------------------------------------

    for i in range(number_of_stocks):

        print("\nEnter details for stock", i + 1)

        while True:

            ticker = input(
                "Enter stock ticker (example: AAPL): "
            ).strip().upper()

            if not ticker:
                print("Ticker cannot be empty.")

            elif ticker in portfolio:
                print("This stock is already entered.")

            else:
                break

        buy_price = get_positive_float(
            "Enter purchase price ($): "
        )

        quantity = get_positive_integer(
            "Enter number of shares: "
        )

        portfolio[ticker] = {
            "buy_price": buy_price,
            "quantity": quantity
        }

    # --------------------------------------
    # CALCULATE PORTFOLIO PERFORMANCE
    # --------------------------------------

    results = []

    total_invested = 0.0
    priced_investment = 0.0
    total_current_value = 0.0
    total_gain_loss = 0.0

    print("\n" + "=" * 88)
    print("                              PORTFOLIO PERFORMANCE")
    print("=" * 88)

    print(
        f"{'Stock':<10} "
        f"{'Buy Price ($)':>14} "
        f"{'Current Price ($)':>18} "
        f"{'Quantity':>10} "
        f"{'Gain/Loss ($)':>15} "
        f"{'Gain/Loss (%)':>15}"
    )

    print("-" * 88)

    # Process every stock
    for ticker, details in portfolio.items():

        buy_price = details["buy_price"]
        quantity = details["quantity"]

        invested_amount = buy_price * quantity

        total_invested += invested_amount

        # Retrieve latest available closing price
        current_price = get_stock_price(ticker)

        if current_price is None:

            print(
                f"{ticker:<10} "
                f"{'Price unavailable':>25}"
            )

            results.append({
                "Stock Symbol": ticker,
                "Buy Price": round(buy_price, 2),
                "Quantity": quantity,
                "Invested Amount": round(invested_amount, 2),
                "Latest Available Price": "",
                "Current Value": "",
                "Profit/Loss": "",
                "Profit/Loss (%)": "",
                "Status": "Price unavailable"
            })

            continue

        # Calculate current market value
        current_value = current_price * quantity

        # Calculate gain or loss
        gain_loss = current_value - invested_amount

        gain_loss_percentage = (
            gain_loss / invested_amount
        ) * 100

        # Update portfolio totals
        priced_investment += invested_amount

        total_current_value += current_value

        total_gain_loss += gain_loss

        # Display individual stock results
        print(
            f"{ticker:<10} "
            f"${buy_price:>13,.2f} "
            f"${current_price:>17,.2f} "
            f"{quantity:>10} "
            f"${gain_loss:>14,.2f} "
            f"{gain_loss_percentage:>14.2f}%"
        )

        # Store results for CSV
        results.append({
            "Stock Symbol": ticker,
            "Buy Price": round(buy_price, 2),
            "Quantity": quantity,
            "Invested Amount": round(invested_amount, 2),
            "Latest Available Price": round(current_price, 2),
            "Current Value": round(current_value, 2),
            "Profit/Loss": round(gain_loss, 2),
            "Profit/Loss (%)": round(gain_loss_percentage, 2),
            "Status": "Successful"
        })

    # --------------------------------------
    # DISPLAY TOTAL PORTFOLIO SUMMARY
    # --------------------------------------

    print("-" * 88)

    print(
        "\nTOTAL INVESTMENT (ALL HOLDINGS): "
        f"${total_invested:,.2f}"
    )

    if priced_investment > 0:

        total_percentage = (
            total_gain_loss / priced_investment
        ) * 100

        print(
            "INVESTMENT WITH AVAILABLE PRICES: "
            f"${priced_investment:,.2f}"
        )

        print(
            "TOTAL CURRENT VALUE: "
            f"${total_current_value:,.2f}"
        )

        print(
            "TOTAL PROFIT/LOSS: "
            f"${total_gain_loss:,.2f}"
        )

        print(
            "TOTAL PROFIT/LOSS (%): "
            f"{total_percentage:.2f}%"
        )

        if total_gain_loss > 0:
            print("\nPortfolio Status: PROFIT")

        elif total_gain_loss < 0:
            print("\nPortfolio Status: LOSS")

        else:
            print("\nPortfolio Status: BREAK EVEN")

    else:

        print("\nNo stock prices could be retrieved.")
        print("Please check your ticker symbols and internet connection.")

    if priced_investment < total_invested:

        print("\nWARNING:")
        print("Some stock prices were unavailable.")
        print("Portfolio performance excludes those holdings.")

    # --------------------------------------
    # GENERATE CSV REPORT
    # --------------------------------------

    save_to_csv(results)

    print("\n" + "=" * 88)
    print("       THANK YOU FOR USING STOCK PORTFOLIO TRACKER!")
    print("=" * 88)


# ------------------------------------------
# 5. PROGRAM EXECUTION
# ------------------------------------------

if __name__ == "__main__":
    main()
