import time
import pandas as pd

from price_fetcher import fetch_historical
from strategy import apply_indicators, generate_signal


watchlist = [
    "RELIANCE",
    "SUZLON",
    "YESBANK"
]

INTERVAL = 300


def run_bot():

    print("Starting Intraday Bot...\n")

    while True:

        dashboard = []

        for symbol in watchlist:

            print(f"Fetching {symbol}")

            df = fetch_historical(symbol)

            if df.empty:
                print("No data\n")
                continue

            df = apply_indicators(df)

            last = df.iloc[-1]

            signal = generate_signal(last)

            row = {
                "Symbol": symbol,
                "Price": round(last["close"], 2),
                "RSI": round(last["rsi"], 2),
                "ADX": round(last["adx"], 2),
                "Signal": signal
            }

            dashboard.append(row)

            print(row, "\n")

        table = pd.DataFrame(dashboard)

        print("\nCurrent Signals")
        print(table)

        print("\nWaiting for next cycle...\n")

        time.sleep(INTERVAL)


if __name__ == "__main__":
    run_bot()