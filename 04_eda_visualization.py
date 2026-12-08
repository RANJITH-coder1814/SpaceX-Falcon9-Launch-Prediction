
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("data/processed/spacex_cleaned.csv")

output_dir = Path("results/eda")
output_dir.mkdir(parents=True, exist_ok=True)

# 1. Launches per year
yearly = df.groupby("year").size()

plt.figure(figsize=(10, 5))
yearly.plot(kind="line", marker="o")
plt.title("Falcon 9 Launches Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Launches")
plt.grid(True)
plt.tight_layout()
plt.savefig(output_dir / "yearly_launches.png")
plt.show()

# 2. Launches by launch site
site_counts = df["launchpad_id"].value_counts()

plt.figure(figsize=(10, 5))
site_counts.plot(kind="bar")
plt.title("Launches by Launch Site")
plt.xlabel("Launch Site ID")
plt.ylabel("Number of Launches")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_dir / "launches_by_site.png")
plt.show()

# 3. Flight number vs landing outcome
landing_df = df.dropna(subset=["landing_success"]).copy()

if not landing_df.empty:
    landing_df["landing_success"] = (
        landing_df["landing_success"].astype(bool)
    )

    plt.figure(figsize=(10, 5))
    for outcome, group in landing_df.groupby("landing_success"):
        plt.scatter(
            group["flight_number"],
            group["year"],
            label=f"Landing success: {outcome}",
            alpha=0.7
        )

    plt.title("Flight Number vs Landing Outcome")
    plt.xlabel("Flight Number")
    plt.ylabel("Year")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_dir / "flight_vs_landing.png")
    plt.show()

print("EDA charts saved in results/eda/")
