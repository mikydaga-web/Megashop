import dask.dataframe as dd

df = dd.read_json(
    "./data_local/json/*.jsonl",
    lines=True
)

risultato = (
    df.groupby("region_id")["amount"]
    .mean()
    .compute()
)

print("\nMEDIA IMPORTI PER REGIONE")
print(risultato)