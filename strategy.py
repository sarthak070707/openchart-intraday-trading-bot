import ta

def apply_indicators(df):

    df["ema9"] = ta.trend.ema_indicator(df["close"], window=9)

    df["rsi"] = ta.momentum.RSIIndicator(
        df["close"], window=14
    ).rsi()

    adx = ta.trend.ADXIndicator(
        high=df["high"],
        low=df["low"],
        close=df["close"],
        window=14
    )

    df["adx"] = adx.adx()
    df["+di"] = adx.adx_pos()
    df["-di"] = adx.adx_neg()

    return df


def generate_signal(row):

    if row["adx"] > 20:

        if (
            row["+di"] > row["-di"]
            and row["close"] > row["ema9"]
            and row["rsi"] > 50
        ):
            return "BUY"

        elif (
            row["-di"] > row["+di"]
            and row["close"] < row["ema9"]
            and row["rsi"] < 50
        ):
            return "SELL"

    if row["close"] > row["ema9"]:
        return "BUY (Weak)"

    if row["close"] < row["ema9"]:
        return "SELL (Weak)"

    return "HOLD"