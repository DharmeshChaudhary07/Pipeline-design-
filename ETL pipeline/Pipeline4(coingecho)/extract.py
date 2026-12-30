import os
import requests
from dotenv import load_dotenv
import pandas as pd



load_dotenv()
header = {'x-cg-demo-api-key'  : os.environ["APIKEY"]}
url = 'https://api.coingecko.com/api/v3/coins/markets'

def extract_coin():
    all_data = []
    for page in range(1,4):
        response = requests.get(url, headers= header, params= {'vs_currency' : 'usd', 'per_page' : 100, 'page': page} , timeout=30)
        response.raise_for_status()
        data = response.json()
        all_data.extend(data)

    df = pd.DataFrame(all_data)
    return df

# print(df['id'].nunique())
# print(df.info())
# print(df.shape)
# print(len(df))