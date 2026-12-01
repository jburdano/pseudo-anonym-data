import pandas as pd

df = pd.read_csv("data/processed/unfaelle_pseudo.csv")
quasi = ["geburtsdatum", "plz", "taetigkeit"]

counts = df.groupby(quasi).size()
print("Kleinste Gruppengröße (k):", counts.min())
print("Anzahl Gruppen mit k < 5:", (counts < 5).sum())
