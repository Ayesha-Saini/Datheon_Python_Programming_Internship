
import csv
from datetime import datetime
from pathlib import Path

import yfinance as yf


CSV_FILE = Path(__file__).with_name("portfolio_summary.csv")


def get_portfolio():
    """Collect stock holdings from the user."""
    portfolio = {}

    print("\n========== STOCK PORTFOLIO TRACKER ==========")
    print("Enter DONE when you have finished adding stocks.\n")

    while True:
        ticker = input("Enter stock ticker: ").strip().upper()

        if ticker == "DONE":
            break

        if not ticker:
            print("Ticker cannot be empty.")
            continue

        if ticker in portfolio:
            print("This stock has already been added.")
            continue

        try:
            buy_price = float(input("Enter purchase price: "))
            quantity = int(input("Enter number of shares: "))

            if buy_price <= 0 or quantity <= 0:
                print("Price and quantity must be greater than zero.")
                continue

            portfolio[ticker] = {
                "buy_price": buy_price,
                "quantity": quantity
            }

            print(f"{ticker} added successfully!\n")

        except ValueError:
            print("Please enter valid numeric values.\n")

    return portfolio


def get_current_price(ticker):
    """Fetch the latest available closing price."""
    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="5d")

        if history.empty:
            print(f"Price unavailable for {ticker}.")
            return None

        prices = history["Close"].dropna()

        if prices.empty:
            return None

        return float(prices.iloc[-1])

    except Exception as error:
        print(f"Error fetching {ticker}: {error}")
        return None


def calculate_portfolio(portfolio):
    """Calculate investment value and profit/loss."""
    results = []

    total_invested = 0
    total_market_value = 0

    for ticker, details in portfolio.items():
        buy_price = details["buy_price"]
        quantity = details["quantity"]

        current_price = get_current_price(ticker)

        if current_price is None:
            print(f"Skipping {ticker} due to unavailable price.")
            continue

        invested = buy_price * quantity
        market_value = current_price * quantity

        profit_loss = market_value - invested
        percentage = (profit_loss / invested) * 100

        total_invested += invested
        total_market_value += market_value

        results.append({
            "ticker": ticker,
            "buy_price": buy_price,
            "current_price": current_price,
            "quantity": quantity,
            "invested": invested,
            "market_value": market_value,
            "profit_loss": profit_loss,
            "percentage": percentage
        })

    total_profit_loss = total_market_value - total_invested

    if total_invested > 0:
        overall_percentage = (
            total_profit_loss / total_invested
        ) * 100
    else:
        overall_percentage = 0

    return (
        results,
        total_invested,
        total_market_value,
        total_profit_loss,
        overall_percentage
    )


def display_portfolio(results, invested, market_value, profit_loss, percentage):
    """Display portfolio performance in the terminal."""
    print("\n" + "=" * 100)
    print("                 STOCK PORTFOLIO PERFORMANCE REPORT")
    print("=" * 100)

    print(
        f"{'TICKER':<12}"
        f"{'BUY PRICE':>12}"
        f"{'CURRENT':>12}"
        f"{'QUANTITY':>10}"
        f"{'INVESTED':>14}"
        f"{'VALUE':>14}"
        f"{'P/L':>12}"
        f"{'P/L %':>10}"
    )

    print("-" * 100)

    for item in results:
        print(
            f"{item['ticker']:<12}"
            f"{item['buy_price']:>12.2f}"
            f"{item['current_price']:>12.2f}"
            f"{item['quantity']:>10}"
            f"{item['invested']:>14.2f}"
            f"{item['market_value']:>14.2f}"
            f"{item['profit_loss']:>12.2f}"
            f"{item['percentage']:>9.2f}%"
        )

    print("-" * 100)

    print(f"\nTotal Invested Capital : {invested:.2f}")
    print(f"Current Portfolio Value: {market_value:.2f}")
    print(f"Total Profit/Loss      : {profit_loss:.2f}")
    print(f"Overall Return         : {percentage:.2f}%")

    print("=" * 100)


def save_to_csv(results):
    """Save portfolio performance to a CSV file."""
    file_exists = CSV_FILE.exists() and CSV_FILE.stat().st_size > 0

    fieldnames = [
        "timestamp",
        "ticker",
        "buy_price",
        "current_price",
        "quantity",
        "invested",
        "market_value",
        "profit_loss",
        "percentage"
    ]

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if not file_exists:
                writer.writeheader()

            for item in results:
                row = item.copy()
                row["timestamp"] = timestamp
                writer.writerow(row)

        print(f"\nPortfolio report saved to: {CSV_FILE.name}")

    except OSError as error:
        print(f"Could not save CSV report: {error}")


def main():
    portfolio = get_portfolio()

    if not portfolio:
        print("No stocks entered. Exiting program.")
        return

    print("\nFetching latest available stock prices...")

    (
        results,
        invested,
        market_value,
        profit_loss,
        percentage
    ) = calculate_portfolio(portfolio)

    if not results:
        print("No valid stock prices found. Report not generated.")
        return

    display_portfolio(
        results,
        invested,
        market_value,
        profit_loss,
        percentage
    )

    save_to_csv(results)


if __name__ == "__main__":
    main()
