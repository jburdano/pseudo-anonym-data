import hmac, hashlib, os
import pandas as pd

KEY = os.environ["PSEUDO_KEY"].encode()

def pseudonymize(value: str) -> str:
    return hmac.new(KEY, str(value).encode(), hashlib.sha256).hexdigest()[:16]

df = pd.read_csv("data/raw/unfaelle.csv")
df["versicherten_nr"] = df["versicherten_nr"].map(pseudonymize)
df = df.drop(columns=["name"])
df.to_csv("data/processed/unfaelle_pseudo.csv", index=False)
