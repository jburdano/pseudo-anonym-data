import random
import pandas as pd
from faker import Faker

fake = Faker("de_DE")
Faker.seed(42)
random.seed(42)

def generate(n: int = 1000) -> pd.DataFrame:
    rows = []
    for i in range(n):
        rows.append({
            "unfall_id": f"U{i:06d}",
            "versicherten_nr": f"V{random.randint(100000, 999999)}",
            "name": fake.name(),
            "geburtsdatum": fake.date_of_birth(minimum_age=16, maximum_age=67),
            "geschlecht": random.choice(["m", "w", "d"]),
            "plz": fake.postcode(),
            "betriebsnummer": f"B{random.randint(10000, 99999)}",
            "unfalldatum": fake.date_between(start_date="-3y", end_date="today"),
            "wegeunfall": random.random() < 0.15,
            "taetigkeit": random.choice(["Pflege", "Montage", "Lager", "Verwaltung", "Bau"]),
            "verletzung": random.choice(["Prellung", "Schnittwunde", "Fraktur", "Verstauchung"]),
            "au_tage": random.randint(0, 120),
        })
    return pd.DataFrame(rows)

if __name__ == "__main__":
    generate().to_csv("data/raw/unfaelle.csv", index=False)
