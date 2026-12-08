
import requests
import folium
from pathlib import Path

url = "https://api.spacexdata.com/v4/launchpads"

response = requests.get(url, timeout=30)
response.raise_for_status()

launchpads = response.json()

# Create map centered around the launch sites
space_map = folium.Map(
    location=[28.5, -80.5],
    zoom_start=5
)

for site in launchpads:
    latitude = site.get("latitude")
    longitude = site.get("longitude")

    if latitude is None or longitude is None:
        continue

    popup_text = f"""
    <b>{site.get('name', 'Unknown')}</b><br>
    Full name: {site.get('full_name', 'Unknown')}<br>
    Status: {site.get('status', 'Unknown')}<br>
    Launch attempts: {site.get('launch_attempts', 'Unknown')}<br>
    Successful launches: {site.get('launch_successes', 'Unknown')}
    """

    folium.Marker(
        location=[latitude, longitude],
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=site.get("name", "Launch site"),
        icon=folium.Icon(color="blue", icon="rocket", prefix="fa")
    ).add_to(space_map)

# Save map
output_dir = Path("results/maps")
output_dir.mkdir(parents=True, exist_ok=True)

space_map.save(output_dir / "spacex_launch_sites.html")

print("Folium map saved!")
