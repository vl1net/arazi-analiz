from fastapi import FastAPI
import requests

# 1. Uygulamayı (Garsonu) Başlatıyoruz
app = FastAPI()

def get_elevation(lat, lon):
    # Ücretsiz API'den yükseklik verisi çeken yardımcı fonksiyon
    url = f"https://api.open-meteo.com/v1/elevation?latitude={lat}&longitude={lon}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()["elevation"][0]
    return None

# 2. Sipariş Noktası (Endpoint) Oluşturuyoruz
# İnternet tarayıcısından "/analiz" adresine girildiğinde burası çalışacak.
@app.get("/analiz")
def analyze_land(lat: float, lon: float):
    
    # --- Senin Eski Kodun Buradan Başlıyor ---
    ele_A = get_elevation(lat, lon)
    
    # 550 metre kuzeyine bakıyoruz (Hassas ölçüm için mesafeyi açtık)
    lat_B = lat + 0.005 
    ele_B = get_elevation(lat_B, lon)
    
    if ele_A is None or ele_B is None:
        return {"hata": "Veri çekilemedi"}

    # Eğim Hesabı
    height_diff = ele_B - ele_A
    distance = 555 # Yaklaşık 555 metre
    slope = (height_diff / distance) * 100
    
    # Yorumlama
    durum = ""
    if abs(slope) < 5:
        durum = "DÜZ ARAZİ (İnşaat Maliyeti Düşük)"
    elif abs(slope) < 15:
        durum = "HAFİF EĞİM (Orta Maliyet)"
    else:
        durum = "DİK EĞİM (Yüksek Maliyet!)"

    # --- Sonuç (JSON olarak dönüyoruz) ---
    return {
        "koordinat": f"{lat}, {lon}",
        "rakim": ele_A,
        "egim_yuzdesi": round(slope, 2),
        "analiz_sonucu": durum
    }