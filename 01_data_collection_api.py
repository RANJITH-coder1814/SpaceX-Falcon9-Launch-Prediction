
import requests
import json
import os
import pandas as pd

# SpaceX API endpoint
url = "https://api.spacexdata.com/v4/launches/past"

# Send GET request
response = requests.get(url, timeout=30)

# Check API response
if response.status_code == 200:
    print("API connection successful!")
else:
    raise Exception(f"API request failed: {response.status_code}")

# Convert response into JSON
launches = response.json()

# Display total launch records
print("Total launch records:", len(launches))

# Inspect the first launch record
print(json.dumps(launches[0], indent=4)[:3000])

# Convert JSON records into a DataFrame
df = pd.json_normalize(launches)

# Display dataset information
print("Dataset shape:", df.shape)
print(df.head())

# Create data directory
os.makedirs("../data/raw", exist_ok=True)

# Save raw JSON
with open("../data/raw/spacex_launches.json", "w") as file:
    json.dump(launches, file, indent=4)

# Save tabular data
df.to_csv("../data/raw/spacex_launches.csv", index=False)

print("Data collection completed!")
