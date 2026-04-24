import time
import requests

def deprem_analiz_sistemi():
    # 1. ADRESSING (URL)
    url = "https://api.orhanaydogdu.com.tr/deprem/kandilli/live"
    url = "https://www.infp.ro/"
    
    try:
        # 2. Fetching Data
        print("🔄 Güncel sismik veriler çekiliyor...")
        response = requests.get(url, timeout=5)
        data = response.json()
        
        earthquakes_data = []
        report_lines = []
        for last_earthquake in data["result"]:
            location = last_earthquake["title"]
            magnitude = float(last_earthquake["mag"])
            depth = last_earthquake["depth"]
            
            # Extract coordinates from geojson (format: [longitude, latitude])
            coordinates = last_earthquake["geojson"]["coordinates"]
            longitude = float(coordinates[0])
            latitude = float(coordinates[1])

            # 4. RISK ANALYSE (Logic with If-Elif-Else)
            if magnitude >= 7.0:
                risk_status = "KRITIK (CRITICAL)"
            elif 5.0 <= magnitude < 7.0:
                risk_status = "ORTA (MODERATE)" # KATEGORİZASYONU DOĞRU OLUŞTUR
            else:
                risk_status = "DÜŞÜK (LOW)"

            # 5. EKRANA YAZDIRMA (Output)
            print("-" * 30)
            print(f"📍 Konum: {location}")
            print(f"📊 Büyüklük: {magnitude}")
            print(f"🕳️ Derinlik: {depth} km")
            print(f"⚠️ Risk Durumu: {risk_status}")
            print("-" * 30)

            report_lines.append(f"Konum: {location} | Büyüklük: {magnitude} | Risk: {risk_status}\n")
            
            earthquakes_data.append({
                "location": location,
                "magnitude": magnitude,
                "depth": depth,
                "risk_status": risk_status,
                "latitude": latitude,
                "longitude": longitude
            })

        # 6. RAPORLAMA (File I/O)
        with open("risk_raporu.txt", "a", encoding="utf-8") as file:
            file.writelines(report_lines)
        print("✅ Analiz raporu risk_raporu.txt dosyasına kaydedildi.")

        # Dictionary olarak veriyi döndürüyoruz
        return earthquakes_data

    except Exception as e:
        print(f"⚠️ Beklenmedik bir hata oluştu: {type(e).__name__}: {e}")
        print(f"Response data keys: {list(data.keys()) if 'data' in locals() else 'No data'}")
        if 'data' in locals() and 'result' in data:
            print(f"Result length: {len(data.get('result', []))}")
            if len(data.get('result', [])) > 0:
                print(f"First result keys: {list(data['result'][0].keys())}")
        return None

if __name__ == "__main__":
    while True:
        deprem_analiz_sistemi()
        print("Sonraki veri 30 sn sonra çekilecek...")
        time.sleep(30)
