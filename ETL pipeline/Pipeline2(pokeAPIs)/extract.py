

# --------------------------------------------------------------
# Project 1: Pokémon loader (pagination)
# --------------------------------------------------------------

# API: PokeAPI, free with no key. Docs: https://pokeapi.co/docs/v2
# New skills: next-URL pagination, offset/limit, a `while url:` loop, a max-page guard, `Session`, retries with backoff.

# What to build
# 1. Call `https://pokeapi.co/api/v2/pokemon?limit=100`. The response has `count`, `next`, `previous` and `results`. `results` only holds each Pokémon's `name` and a detail `url`.
# 2. Write a loop that follows `next` until it is `None`, collecting every page of the list.
# 3. For each Pokémon, call its detail URL to get `id`, `height`, `weight`, `base_experience` and types. Because that is one request per Pokémon, it forces you to use a `Session` and be polite with `time.sleep`.
# 4. Land the raw JSON in `bronze/`, flatten it, and load `pokemon` and `pokemon_types` tables into Postgres.

# Checklist
# - After loading, `SELECT COUNT(*)` should match the `count` field from the API. If it doesn't, your pagination lost data.
# - Do the same job a second time using `limit` and `offset` instead of following `next`, so you've practised both styles.
# - Cache the detail responses on disk so a re-run doesn't call the API again for the same Pokémon.
# - Add `timeout`, `raise_for_status()` and the `Retry` adapter.

import os
import time
import pandas as pd
import requests
import json

# Write a loop that follows next until it is None, collecting every page of the list
session = requests.Session()
all_pokemon = []
url = 'https://pokeapi.co/api/v2/pokemon?limit=100'
os.makedirs('bronze', exist_ok=True)


while url is not None:
    response = session.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    all_pokemon.extend(data['results'])
    url = data['next']

details = []
raw = []
for pokemon in all_pokemon:
    response = session.get(pokemon['url'], timeout=10)
    response.raise_for_status()
    data = response.json()

    record = {
        'id' : data['id'],
        'height' : data['height'], 
        'weight' : data['weight'],
        'base_experience' : data['base_experience'],
        'types': [t['type']['name']for t in data['types']]  # go into 'type', take 'name']
        }
    details.append(record)
    time.sleep(0.1)

    raw.append(data)
with open(f'bronze_pokemon/pokeinfo.json', 'w') as f:
    json.dump(raw,f)

# df = pd.DataFrame(details)
# print(df.shape)  # expect (1351, 5)
# print(df.head())
