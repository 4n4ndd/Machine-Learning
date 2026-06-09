import pandas as pd
df = pd.read_csv("data.csv", index_col="Name")
# print(df["Name"].to_string())
# print(df.loc["Charizard":"Blastoise",["Height","Weight"]])
pokemon = input("Enter Pokemon Name: ")

try:
    print(df.loc[pokemon])
except KeyError:
    print(f"Pokemon {pokemon} does not exist")