
import pandas as pd
from pathlib import Path

from dash import Dash, dcc, html
import plotly.express as px

DATA_FILE = Path("data/processed/spacex_cleaned.csv")

df = pd.read_csv(DATA_FILE)

app = Dash(__name__)

# Landing outcome pie chart
landing = df.dropna(subset=["landing_success"]).copy()

landing["Landing Outcome"] = landing["landing_success"].map({
    True: "Successful",
    False: "Unsuccessful",
    1: "Successful",
    0: "Unsuccessful"
})

pie_data = landing["Landing Outcome"].value_counts().reset_index()
pie_data.columns = ["Landing Outcome", "Count"]

pie = px.pie(
    pie_data,
    names="Landing Outcome",
    values="Count",
    title="First Stage Landing Outcomes"
)

# Yearly launch trend
yearly = df.groupby("year").size().reset_index(name="Launches")

trend = px.line(
    yearly,
    x="year",
    y="Launches",
    markers=True,
    title="Falcon 9 Launches by Year"
)

charts = [
    dcc.Graph(figure=pie),
    dcc.Graph(figure=trend)
]

# Add payload scatter when payload data is available
if "payload_mass_kg" in df.columns:
    payload_df = df.dropna(
        subset=["payload_mass_kg", "landing_success"]
    ).copy()

    payload_df["Landing Outcome"] = payload_df["landing_success"].map({
        True: "Successful",
        False: "Unsuccessful",
        1: "Successful",
        0: "Unsuccessful"
    })

    scatter = px.scatter(
        payload_df,
        x="payload_mass_kg",
        y="landing_success",
        color="Landing Outcome",
        hover_data=["flight_number"],
        title="Payload Mass vs Landing Outcome",
        labels={
            "payload_mass_kg": "Payload Mass (kg)",
            "landing_success": "Landing Outcome"
        }
    )

    charts.append(dcc.Graph(figure=scatter))
else:
    charts.append(html.P(
        "Payload scatter plot will be available after payload mass is added to the dataset."
    ))

app.layout = html.Div([
    html.H1("SpaceX Falcon 9 Launch Analytics"),
    html.P("Interactive analysis of historical Falcon 9 launch records."),
    *charts
])

if __name__ == "__main__":
    app.run(debug=True)
