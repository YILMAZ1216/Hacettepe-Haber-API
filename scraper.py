import requests
from bs4 import BeautifulSoup

def haberleri_getir():
    # Gazete Hacettepe "Projeler" sayfası
    url = "https://gazete.hacettepe.edu.tr/tr/haberler/projeler-2"
    
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, "html.parser")
        
        haber_listesi = []
        # Haber kartlarını seçiyoruz
        haber_kartlari = soup.find_all("div", class_="haber2")
        
        for kart in haber_kartlari:
            # Başlık ve Bağlantı
            baslik_etiketi = kart.find("div", class_="haber2_baslik").find("a")
            baslik = baslik_etiketi.text.strip()
            link = "https://gazete.hacettepe.edu.tr" + baslik_etiketi["href"]
            
            # Görsel URL (style içinden çekiyoruz)
            resim_div = kart.find("div", class_="haber2_resim")
            resim_url = ""
            if resim_div and 'style' in resim_div.attrs:
                style = resim_div['style']
                if "url(" in style:
                    # url(/fs_/...) kısmını ayıklayıp tam adrese çeviriyoruz
                    resim_url = "https://gazete.hacettepe.edu.tr" + style.split("url(")[1].split(")")[0].replace("'", "").replace('"', '')

            # Yazar ve Tarih
            yazan_bilgisi = kart.find("div", class_="haber_yazan").text.strip()
            # "admin / 11.03.2026" formatını bölüyoruz
            yazar, tarih = yazan_bilgisi.split(" / ") if " / " in yazan_bilgisi else (yazan_bilgisi, "")

            # Kısa Özet
            ozet = kart.find("div", class_="haber2_ozet").text.strip()

            # Verileri sözlük yapısına ekle
            haber_listesi.append({
                "baslik": baslik,
                "gorsel": resim_url,
                "yazar": yazar,
                "tarih": tarih,
                "ozet": ozet,
                "url": link
            })
        
        return haber_listesi

    except Exception as e:
        return {"hata": str(e)}