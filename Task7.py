import pandas as pd
import folium
from folium.plugins import MarkerCluster
df = pd.read_csv("Dataset.csv")
df = df.dropna(subset=["Latitude", "Longitude"])
restaurant_map = folium.Map(
    location=[df["Latitude"].mean(), df["Longitude"].mean()],
    zoom_start=4
)
marker_cluster = MarkerCluster().add_to(restaurant_map)
for index, row in df.iterrows():
    popup_text = (
        f"<b>{row['Restaurant Name']}</b><br>"
        f"City: {row['City']}<br>"
        f"Cuisine: {row['Cuisines']}<br>"
        f"Rating: {row['Aggregate rating']} ⭐"
    )
    folium.Marker(
        location=[row["Latitude"], row["Longitude"]],
        popup=popup_text
    ).add_to(marker_cluster)
restaurant_map.save("Restaurant_Geographic_Analysis.html")
print("Map created successfully!")
print("File saved as Restaurant_Geographic_Analysis.html")