
import json
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/spacex_launches.json")
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

with open(input_file, "r", encoding="utf-8") as file:
    launches = json.load(file)

records = []

for launch in launches:
    cores = launch.get("cores") or []
    first_core = cores[0] if cores else {}

    records.append({
        "flight_number": launch.get("flight_number"),
        "name": launch.get("name"),
        "date_utc": launch.get("date_utc"),
        "year": (
            pd.to_datetime(launch.get("date_utc"), errors="coerce").year
            if launch.get("date_utc") else None
        ),
        "rocket_id": launch.get("rocket"),
        "launchpad_id": launch.get("launchpad"),
        "payload_ids": launch.get("payloads"),
        "success": launch.get("success"),
        "landing_success": first_core.get("landing_success"),
        "landing_type": first_core.get("landing_type"),
        "reused": first_core.get("reused")
    })

df = pd.DataFrame(records)

# Convert date and numeric fields
df["date_utc"] = pd.to_datetime(df["date_utc"], errors="coerce", utc=True)
df["year"] = df["date_utc"].dt.year

# Remove records without a usable date
df = df.dropna(subset=["date_utc"])

# Remove duplicate launch records
df = df.drop_duplicates(subset=["flight_number"])

df.to_csv(output_dir / "spacex_cleaned.csv", index=False)

print("Data wrangling completed!")
print("Dataset shape:", df.shape)
print(df.isnull().sum())
print(df.head())
