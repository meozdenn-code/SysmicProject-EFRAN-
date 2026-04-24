import time
import requests
import folium

def deprem_analiz_sistemi():
    # 1. ADRESSING (URL)
    url = "https://api.orhanaydogdu.com.tr/deprem/kandilli/live"
    
    try:
        # 2. Fetching Data
        print("🔄 Güncel sismik veriler çekiliyor...")
        response = requests.get(url)
        data = response.json() # Convert to library
        
        # 3. Parsing Data
        # Getting FİRST earthquake data for analysis
        last_earthquake = data["result"][0]
        
        location = last_earthquake["title"]
        magnitude = float(last_earthquake["mag"])
        depth = last_earthquake["depth"]

        # 4. RİSK ANALYSE (Logic with If-Elif-Else)
        if magnitude >= 7.0:
            risk_status = "KRITIK (CRITICAL)"
            color = "red"
        elif 5.0 <= magnitude < 7.0:
            risk_status = "ORTA (MODERATE)"
            color = "orange"
        else:
            risk_status = "DÜŞÜK (LOW)"
            color = "yellow"

        # 5. EKRANA YAZDIRMA (Output)
        print("-" * 30)
        print(f"📍 Konum: {location}")
        print(f"📊 Büyüklük: {magnitude}")
        print(f"🕳️ Derinlik: {depth} km")
        print(f"⚠️ Risk Durumu: {risk_status}")
        print("-" * 30)

        # 6. RAPORLAMA (File I/O)
        with open("risk_raporu.txt", "a", encoding="utf-8") as file:
            file.write(f"Konum: {location} | Büyüklük: {magnitude} | Risk: {risk_status}\n")
        print("✅ Analiz raporu 'risk_raporu.txt' dosyasına kaydedildi.")

        # 7. CREATE THE MAP with earthquake data
        print("🗺️ Harita oluşturuluyor...")
        my_map = folium.Map(location=[39.0, 35.0], zoom_start=10, tiles="CartoDB dark_matter")

        # 8. ADD A WAVE (Circle Marker)
        folium.CircleMarker(
            location=[39.0, 35.0],
            radius=magnitude * 3,
            color=color,
            fill=True,
            fillColor=color,
            fillOpacity=0.7,
            popup=f"📍 {location}<br>📊 Magnitude: {magnitude}<br>⚠️ {risk_status}",
            tooltip=f"{location} - {risk_status}"
        ).add_to(my_map)

        # 9. SAVE THE MAP
        my_map.save("test_map.html")
        print("✅ Map saved! Double-click 'test_map.html' in your folder to open it in Chrome/Edge/Safari.")

    except requests.exceptions.ConnectionError:
        print("❌ Hata: İnternet bağlantınızı kontrol edin!")
    except Exception as e:
        print(f"⚠️ Beklenmedik bir hata oluştu: {e}")

if __name__ == "__main__":
    deprem_analiz_sistemi()
