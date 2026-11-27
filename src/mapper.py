import os
import folium
import config.settings as settings

def generate_interactive_map(df_detections, start_coords, end_coords):
    if df_detections.empty:
        print("No detections found. Map was not created.")
        return None
        
    mid_lat = (start_coords[0] + end_coords[0]) / 2
    mid_lon = (start_coords[1] + end_coords[1]) / 2

    if not settings.CARTO_API_KEY:
        raise RuntimeError(
            "CARTO_API_KEY is missing. Add your key to the project's .env file."
        )

    road_map = folium.Map(location=[mid_lat, mid_lon], zoom_start=14, tiles=None)
    folium.TileLayer(
        tiles=(
            "https://basemaps.cartocdn.com/rastertiles/voyager/"
            f"{{z}}/{{x}}/{{y}}{{r}}.png?key={settings.CARTO_API_KEY}"
        ),
        attr='&copy; OpenStreetMap contributors &copy; CARTO',
        name="CARTO Voyager",
    ).add_to(road_map)
    
    # Plot Route
    folium.PolyLine(
        locations=[list(start_coords), list(end_coords)],
        color="blue",
        weight=3,
        opacity=0.7,
        tooltip="Vehicle Traveled Route"
    ).add_to(road_map)
    
    colors = {"Pothole": "red", "Crack": "orange", "Manhole": "green"}
    
    for _, row in df_detections.iterrows():
        folium.CircleMarker(
            location=[row['Latitude'], row['Longitude']],
            radius=6,
            color=colors.get(row['Class'], 'black'),
            fill=True,
            fill_color=colors.get(row['Class'], 'black'),
            fill_opacity=0.8,
            popup=f"<b>{row['Class']}</b><br>Confidence: {row['Confidence']:.2%}<br>Time: {row['Timestamp']}"
        ).add_to(road_map)
        
    map_html_path = os.path.join(settings.OUTPUT_MAPS_DIR, "interactive_damage_map.html")
    road_map.save(map_html_path)
    print(f"Map successfully built and saved to: {map_html_path}")
    return map_html_path
