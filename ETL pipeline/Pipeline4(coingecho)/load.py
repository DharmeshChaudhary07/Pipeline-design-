
import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
host = 'localhost'
port = 5432
user = 'postgres'
password = os.environ["password"]
db_name = 'coingecho'

engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db_name}')

queries = {
    "coins": """
        INSERT INTO coins (coin_id, symbol, name)
        VALUES (:coin_id, :symbol, :name)
        ON CONFLICT (coin_id) DO UPDATE
        SET symbol = EXCLUDED.symbol, name = EXCLUDED.name
    """,
    "price_history": """
        INSERT INTO price_history (coin_id, fetched_at, current_price, market_cap, total_volume)
        VALUES (:coin_id, :fetched_at, :current_price, :market_cap, :total_volume)
        ON CONFLICT (coin_id, fetched_at) DO NOTHING
    """
}


def load_to_postgres(df, table_name):
    with engine.begin() as conn:  # commits on success, rolls back on error
        conn.execute(text(queries[table_name]), df.to_dict("records"))

    print(f'{table_name}: {len(df)} rows processed')

def update_watermark():
    with engine.begin() as conn:
        conn.execute(text("""
            INSERT INTO watermark (job_name, last_success_at)
            VALUES ('crypto_prices', NOW())
            ON CONFLICT (job_name) DO UPDATE
            SET last_success_at = EXCLUDED.last_success_at
        """))