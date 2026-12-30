import time
import requests
import pandas as pd
from extract import header
from load import load_to_postgres

coin_ids = ["bitcoin", "ethereum", "solana"]


def backfill_coin(coin_id):
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    response = requests.get(url, headers=header, params={"vs_currency": "usd", "days": 30}, timeout=30)
    response.raise_for_status()
    data = response.json()

    df = pd.DataFrame(data["prices"], columns=["time", "current_price"])
    df["market_cap"] = [value for _, value in data["market_caps"]]
    df["total_volume"] = [value for _, value in data["total_volumes"]]

    df["coin_id"] = coin_id
    df["fetched_at"] = pd.to_datetime(df["time"], unit="ms", utc=True).dt.floor("h")
    df = df.drop_duplicates(subset="fetched_at")

    return df.drop(columns="time")


if __name__ == "__main__":
    for coin_id in coin_ids:
        load_to_postgres(backfill_coin(coin_id), "price_history")
        time.sleep(3) 