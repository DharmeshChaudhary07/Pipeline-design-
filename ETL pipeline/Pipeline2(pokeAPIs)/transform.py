
import pandas as pd
import json
from load import load_to_postgres


pokemon_rows = []
types_row = []
with open("bronze/pokeinfo.json", "r", encoding= "utf-8") as file:
    data = json.load(file)

    for pokemon in data:
        pokemon_rows.append({
            "id": pokemon["id"],
            "name": pokemon["name"],
            "height": pokemon["height"],
            "weight": pokemon["weight"],
            "base_experience": pokemon["base_experience"]
        })
        print(pokemon["types"])


        for t in pokemon['types']:
            types_row.append({
                "pokemon_id": pokemon["id"],
                "type": t["type"]["name"]
        })
            
df = pd.DataFrame(pokemon_rows)
df1 = pd.DataFrame(types_row)


load_to_postgres(df, 'pokemon')
load_to_postgres(df1, 'pokemon_types')

