
import sqlite3
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/processed/spacex_cleaned.csv")

Path("data/processed").mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect("data/processed/spacex.db")

df.to_sql("launches", connection, if_exists="replace", index=False)

queries = {
    "Total launches": """
        SELECT COUNT(*) AS total_launches
        FROM launches;
    """,

    "Launches by year": """
        SELECT year, COUNT(*) AS total_launches
        FROM launches
        GROUP BY year
        ORDER BY year;
    """,

    "Launches by site": """
        SELECT launchpad_id, COUNT(*) AS total_launches
        FROM launches
        GROUP BY launchpad_id
        ORDER BY total_launches DESC;
    """,

    "Landing outcomes": """
        SELECT landing_success, COUNT(*) AS total
        FROM launches
        GROUP BY landing_success;
    """,

    "Successful landings by site": """
        SELECT launchpad_id, COUNT(*) AS successful_landings
        FROM launches
        WHERE landing_success = 1
        GROUP BY launchpad_id
        ORDER BY successful_landings DESC;
    """
}

for title, query in queries.items():
    print("\n", title)
    print(pd.read_sql_query(query, connection))

connection.close()
print("\nSQL analysis completed!")
