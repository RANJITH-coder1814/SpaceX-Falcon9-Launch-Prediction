
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path

url = "https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches"

headers = {"User-Agent": "Mozilla/5.0 (compatible; SpaceXCapstone/1.0)"}
response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Extract tables from the webpage
tables = pd.read_html(response.text)

# Find a table containing launch information
launch_tables = [
    table for table in tables
    if any("launch date" in str(col).lower()
           for col in table.columns)
]

if not launch_tables:
    raise ValueError("Could not find a launch table. Inspect the webpage structure.")

df = max(launch_tables, key=len)

# Save scraped records
output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

df.to_csv(output_dir / "spacex_wikipedia_launches.csv", index=False)

print("Web scraping completed!")
print("Extracted rows and columns:", df.shape)
print(df.head())
