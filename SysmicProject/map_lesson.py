import folium
import Project
import time

if __name__ == "__main__":
    while True:
        earthquake_data = Project.deprem_analiz_sistemi()
        if earthquake_data:
            # 1. CREATE THE MAP
            # Center the map on Turkey to see all earthquakes
            my_map = folium.Map(location=[39.0, 35.0], zoom_start=6, tiles="CartoDB dark_matter")

            for eq in earthquake_data:
                magnitude = eq["magnitude"]
                risk_status = eq["risk_status"]
                location = eq["location"]
                depth = eq["depth"]
                latitude = eq["latitude"]
                longitude = eq["longitude"]

                # 2. ADD A WAVE (Circle Marker with actual earthquake location)
                if risk_status == "KRITIK (CRITICAL)":
                    color = "red"
                elif risk_status == "ORTA (MODERATE)":
                    color = "yellow"
                elif risk_status == "DÜŞÜK (LOW)":
                    color = "green"
                else:
                    color = "gray"

                circle_html = f"""<style>
                @keyframes pulse {{
                    0% {{ transform: scale(0.5); opacity: 1; }}
                    100% {{ transform: scale(2.5); opacity: 0; }}
                }}
                </style>
                <div style="width: 40px; height: 40px; background-color: {color}; border-radius: 50%; animation: pulse 1.5s infinite;"></div>"""
                
                folium.Marker(
                    location=[latitude, longitude],
                    icon=folium.DivIcon(html=circle_html),
                    popup=f"📍 {location}<br>📊 Büyüklük: {magnitude}<br>🕳️ Derinlik: {depth} km<br>⚠️ {risk_status}"
                ).add_to(my_map)

            # 3. SAVE THE MAP with auto-refresh
            # Add meta refresh tag to the map's header for automatic reloading
            my_map.get_root().header.add_child(folium.Element('<meta http-equiv="refresh" content="30">'))
            my_map.save("test_map.html")

            print("✅ Map saved with auto-refresh! Double-click 'test_map.html' in your folder to open it in Chrome/Edge/Safari.")
            print("🔄 The page will auto-refresh every 30 seconds with the latest earthquake data.")
            print("⏰ Next update in 30 seconds...")
        else:
            print("❌ No earthquake data available to create the map.")
            print("⏰ Retrying in 30 seconds...")

        time.sleep(30)
