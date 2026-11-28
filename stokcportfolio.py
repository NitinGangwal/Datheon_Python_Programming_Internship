#Python Programming Internship-Datheon
#Task-2  "Stock Portfolio and performance Tracker"

import csv
import os

# Fallback stock prices (agar external S&P 500 CSV file available na ho)
DEFAULT_PRICES = {
    "AAPL": 225.50,
    "MSFT": 420.00,
    "GOOGL": 175.25,
    "AMZN": 190.80,
    "TSLA": 250.40,
    "NVDA": 135.60,
    "META": 510.00,
    "NFLX": 680.30
}

def load_prices_from_csv(filename="sp500_tickers.csv"):
    """Agar folder mein S&P 500 CSV file hai, toh usse prices load karega."""
    prices = DEFAULT_PRICES.copy()
    if os.path.exists(filename):
        try:
            with open(filename, mode="r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Common column names check karna (Symbol/Ticker aur Price/Close)
                    symbol = row.get("Symbol") or row.get("Ticker") or row.get("symbol")
                    price = row.get("Price") or row.get("Close") or row.get("Current Price") or row.get("price")
                    if symbol and price:
                        prices[symbol.strip().upper()] = float(price)
            print(f"✅ Loaded stock prices from '{filename}'.")
        except Exception as e:
            print(f"⚠️ Could not read '{filename}', using built-in stock prices. ({e})")
    return prices

def track_portfolio():
    stock_prices = load_prices_from_csv()
    portfolio = {}

    print("=====================================================")
    print("       STOCK PORTFOLIO PERFORMANCE TRACKER           ")
    print("=====================================================")
    print("Sample Available Tickers:", ", ".join(list(DEFAULT_PRICES.keys())))
    print("Type 'DONE' when you finish adding stocks.\n")

    # Step 1: User se stock details lena aur dictionary mein store karna
    while True:
        ticker = input("Enter Stock Ticker Symbol (or 'DONE' to finish): ").strip().upper()
        if ticker == "DONE":
            break
        if not ticker:
            continue

        try:
            quantity = float(input(f"Enter number of shares for {ticker}: "))
            buy_price = float(input(f"Enter buy price per share for {ticker} ($): "))
            if quantity <= 0 or buy_price < 0:
                print("⚠️ Quantity must be positive and price cannot be negative.\n")
                continue
        except ValueError:
            print("⚠️ Invalid number! Please enter numeric values for quantity and price.\n")
            continue

        # Current market price check karna
        if ticker in stock_prices:
            current_price = stock_prices[ticker]
            print(f"ℹ️ Found current market price for {ticker}: ${current_price:.2f}")
        else:
            try:
                current_price = float(input(f"Ticker '{ticker}' not in database. Enter current market price ($): "))
            except ValueError:
                print("⚠️ Invalid price. Skipping this stock.\n")
                continue

        # Agar stock pehle se add hai toh average/update karna
        if ticker in portfolio:
            old_qty = portfolio[ticker]["quantity"]
            old_invested = portfolio[ticker]["invested"]
            new_qty = old_qty + quantity
            new_invested = old_invested + (quantity * buy_price)
            portfolio[ticker]["quantity"] = new_qty
            portfolio[ticker]["buy_price"] = new_invested / new_qty
            portfolio[ticker]["invested"] = new_invested
            portfolio[ticker]["current_price"] = current_price
        else:
            portfolio[ticker] = {
                "quantity": quantity,
                "buy_price": buy_price,
                "invested": quantity * buy_price,
                "current_price": current_price
            }
        print(f"✅ Added {quantity} shares of {ticker}.\n")

    if not portfolio:
        print("\nNo stocks entered. Exiting tracker.")
        return

    # Step 2: Portfolio performance calculate karna aur display karna
    total_invested = 0.0
    total_current_value = 0.0
    summary_rows = []

    print("\n" + "=" * 85)
    print(f"{'TICKER':<10} {'QTY':<8} {'BUY ($)':<12} {'CURR ($)':<12} {'INVESTED ($)':<15} {'VALUE ($)':<15} {'GAIN/LOSS %'}")
    print("=" * 85)

    for ticker, data in portfolio.items():
        qty = data["quantity"]
        buy = data["buy_price"]
        curr = data["current_price"]
        invested = data["invested"]
        current_val = qty * curr
        gain_loss = current_val - invested
        pct_change = ((curr - buy) / buy * 100) if buy > 0 else 0.0

        total_invested += invested
        total_current_value += current_val

        print(f"{ticker:<10} {qty:<8.2f} {buy:<12.2f} {curr:<12.2f} {invested:<15.2f} {current_val:<15.2f} {pct_change:+.2f}%")

        summary_rows.append([
            ticker,
            round(qty, 2),
            round(buy, 2),
            round(curr, 2),
            round(invested, 2),
            round(current_val, 2),
            round(gain_loss, 2),
            f"{pct_change:+.2f}%"
        ])

    total_gain_loss = total_current_value - total_invested
    total_pct = ((total_current_value - total_invested) / total_invested * 100) if total_invested > 0 else 0.0

    print("=" * 85)
    print(f"Total Invested Capital : ${total_invested:,.2f}")
    print(f"Current Portfolio Value: ${total_current_value:,.2f}")
    print(f"Overall Gain / Loss    : ${total_gain_loss:+,.2f} ({total_pct:+.2f}%)")
    print("=" * 85)

    # Step 3: Results ko 'portfolio_summary.csv' mein save karna
    output_file = "portfolio_summary.csv"
    with open(output_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Ticker", "Quantity", "Avg Buy Price ($)", "Current Price ($)",
            "Total Invested ($)", "Current Value ($)", "Gain/Loss ($)", "Return (%)"
        ])
        writer.writerows(summary_rows)
        writer.writerow([])
        writer.writerow(["TOTAL", "", "", "", round(total_invested, 2), round(total_current_value, 2), round(total_gain_loss, 2), f"{total_pct:+.2f}%"])

    print(f"\n💾 Portfolio summary successfully exported to '{output_file}'!")

if __name__ == "__main__":
    track_portfolio()


