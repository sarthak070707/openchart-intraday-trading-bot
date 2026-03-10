import datetime
import pandas as pd
from openchart import NSEData

nse = NSEData()
nse.download()

def fetch_historical(symbol, exchange="NSE", days=5, interval="5m"):
    
    end_date = datetime.datetime.now()
    start_date = end_date - datetime.timedelta(days=days)

    df = nse.historical(
        symbol=symbol,
        exchange=exchange,
        start=start_date,
        end=end_date,
        interval=interval
    )

    if df.empty:
        return pd.DataFrame()

    df.columns = df.columns.str.lower()
    df.reset_index(drop=True, inplace=True)

    return df


def get_latest_price(symbol, exchange="NSE"):

    df = fetch_historical(symbol, exchange, 1, "5m")

    if df.empty:
        return None

    last = df.iloc[-1]

    return {
        "symbol": symbol,
        "price": last["close"],
        "time": last["timestamp"]
    }