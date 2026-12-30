
import pandas as pd
from extract import extract_coin

def transform_coin():
    df = extract_coin()
    df = df.rename(columns={'id':"coin_id"})
    df["fetched_at"] = pd.Timestamp.now(tz="UTC").floor("h")
    df = df.drop_duplicates(subset="coin_id")

    coins = df[["coin_id", "symbol", "name"]]
    price_history = df[["coin_id", "fetched_at", "current_price", "market_cap", "total_volume"]]

    return coins, price_history

if __name__ == "__main__":
    coin, price = transform_coin()
    print(coin.shape)
    print(price.shape)