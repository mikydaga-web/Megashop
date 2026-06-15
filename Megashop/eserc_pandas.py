import pandas as pd
import glob

files = glob.glob("./data_local/json/*.jsonl")

totale_generale = 0

for file in files:
    df = pd.read_json(file, lines=True)

    totale_file = df["amount"].sum()

    print(f"{file} -> {totale_file:.2f}")

    totale_generale += totale_file

print("\nTOTALE GENERALE:", round(totale_generale, 2))