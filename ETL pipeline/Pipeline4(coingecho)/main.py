from transform import transform_coin
from load import load_to_postgres, update_watermark


def main():
    coins, price_history = transform_coin()
    load_to_postgres(coins, "coins")
    load_to_postgres(price_history, "price_history")
    update_watermark()


if __name__ == "__main__":
    main()