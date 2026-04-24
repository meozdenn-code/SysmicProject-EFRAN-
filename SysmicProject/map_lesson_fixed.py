import folium
import Project
import time

if __name__ == "__main__":
    while True:
        earthquake_data = Project.deprem_analiz_sistemi()
        if earthquake_data:
            magnitude = earthquake_data["magnitude"]
            risk_status = earthquake_data["risk_status"]
            location = earthquake_data["location"]
            depth = earthquake_data["depth"]
            latitude = earthquake_data["latitude"]
            longitude = earthquake_data["longitude"]
            
            # 1. CREATE THE MAP
            # Center the map on the actual earthquake location
            my_map = folium.Map(location=[latitude, longitude], zoom_start=10, tiles="CartoDB dark_matter")

            # 2. ADD A WAVE (Circle Marker with actual earthquake location)
            # We tell the marker to attach itself to 'my_map' using .add_to(my_map)
            if risk_status == "KRITIK (CRITICAL)":
                circle_html = """<style>
        @keyframes pulse {
            0% { transform: scale(0.5); opacity: 1; }
            100% { transform: scale(2.5); opacity: 0; }
        }
        </style>
        <div style="width: 40px; height: 40px; background-color: red; border-radius: 50%; animation: pulse 1.5s infinite;"></div>"""
                folium.Marker(
            location=[latitude, longitude],
            icon=folium.DivIcon(html=circle_html),
            popup=f"📍 {location}<br>📊 Magnitude: {magnitude}<br>🕳️ Depth: {depth} km<br>⚠️ {risk_status}"
        ).add_to(my_map)
            elif risk_status == "ORTA (MODERATE)":
                    circle_html = """<style>
        @keyframes pulse {
            0% { transform: scale(0.5); opacity: 1; }
            100% { transform: scale(2.5); opacity: 0; }
        }
        </style>
        <div style="width: 40px; height: 40px; background-color: yellow; border-radius: 50%; animation: pulse 1.5s infinite;"></div>"""
                    folium.Marker(
            location=[latitude, longitude],
            icon=folium.DivIcon(html=circle_html),
            popup=f"📍 {location}<br>📊 Magnitude: {magnitude}<br>🕳️ Depth: {depth} km<br>⚠️ {risk_status}"
        ).add_to(my_map)
            elif risk_status == "DÜŞÜK (LOW)":
                    circle_html = """<style>
        @keyframes pulse {
            0% { transform: scale(0.5); opacity: 1; }
            100% { transform: scale(2.5); opacity: 0; }
        }
        </style>
        <div style="width: 40px; height: 40px; background-color: green; border-radius: 50%; animation: pulse 1.5s infinite;"></div>"""
                    folium.Marker(
            location=[latitude, longitude],
            icon=folium.DivIcon(html=circle_html),
            popup=f"📍 {location}<br>📊 Magnitude: {magnitude}<br>🕳️ Depth: {depth} km<br>⚠️ {risk_status}"
        ).add_to(my_map)
            else:
                print("Unknown risk status. No additional marker added.")
            # 3. SAVE THE MAP
            my_map.save("test_map.html")
            print("✅ Map saved! Double-click 'test_map.html' in your folder to open it in Chrome/Edge/Safari.")
            print("⏰ Next update in 30 seconds...")
        else:
            print("❌ No earthquake data available to create the map.")
            print("⏰ Retrying in 30 seconds...")
        
        time.sleep(30)