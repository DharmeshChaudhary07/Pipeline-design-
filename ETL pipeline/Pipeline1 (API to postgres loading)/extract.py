
import pandas as pd
import requests

BASE_URL = "https://fakestoreapi.com"

def extract_product():
    url = f'{BASE_URL}/products'
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    product_df = pd.DataFrame(data)
    return product_df



def extract_users():
    url = f'{BASE_URL}/users'
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    users_df = pd.DataFrame(data)
    return users_df



# ------------------------------------------------------------------------------
# import pandas as pd
# import requests

# url = 'https://fakestoreapi.com/products'
# response = requests.get(url)
# data = response.json()
# data = pd.json_normalize(data)
# print(data)

# ----------

# import pandas as pd
# import requests

# url = 'https://fakestoreapi.com/users'
# response = requests.get(url)
# data = response.json()
# data = pd.json_normalize(data)
# print(data)