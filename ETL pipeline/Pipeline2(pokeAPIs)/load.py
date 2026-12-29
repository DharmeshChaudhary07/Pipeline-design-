
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv


load_dotenv()
host = 'localhost'
port = 5432
user = 'postgres'
password = os.environ["password"]
db_name = 'pokeAPI'


def load_to_postgres(df,table_name):
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db_name}')
    
    df.to_sql(table_name,
              engine,
              if_exists = 'replace',
              index = False)

    print('Data loaded to postgres successfully')

