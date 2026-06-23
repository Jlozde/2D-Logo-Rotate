import math
import os
from PIL import Image


def donen_resim_olustur(girdi_resim_yolu, cikti_klasoru):
    # Çıktı klasörü yoksa oluştur
    if not os.path.exists(cikti_klasoru):
        os.makedirs(cikti_klasoru)

    try:
        # Resmi yükle ve arka planı şeffaf olanlar için RGBA formatına çevir
        orijinal_resim = Image.open(girdi_resim_yolu).convert("RGBA")
    except Exception as e:
        print(f"Resim yüklenirken hata oluştu: {e}")
        return

    # Orijinal genişlik ve yükseklik değerlerini al
    W, H = orijinal_resim.size

    print(f"İşlem başlıyor... {girdi_resim_yolu} 360 derece döndürülüyor.")

    for derece in range(360):
        # 3B dönüş efekti için açının kosinüsünü alıyoruz.
        # "abs" (mutlak değer) kullanıyoruz çünkü arka yüzünün de 
        # ayna görüntüsü olmamasını, yazıların düz okunmasını istiyoruz.
        olcek = abs(math.cos(math.radians(derece)))

        # Yeni genişliği hesapla
        yeni_genislik = int(W * olcek)

        # Genişlik tamamen 0 olursa Pillow hata verir, bu yüzden minimum 1 piksel yapıyoruz
        if yeni_genislik == 0:
            yeni_genislik = 1

            # Resmi yüksekliği bozmadan sadece genişlikten sıkıştırarak yeniden boyutlandır
        # Yüksek kalite için LANCZOS filtresi kullanıyoruz
        yeniden_boyutlanmis = orijinal_resim.resize((yeni_genislik, H), Image.Resampling.LANCZOS)

        # Orijinal boyutta, arka planı tamamen şeffaf boş bir tuval (canvas) oluştur
        tuval = Image.new("RGBA", (W, H), (255, 255, 255, 0))

        # Daralan resmi tam ortaya yerleştirmek için X eksenindeki boşluğu hesapla
        x_offset = (W - yeni_genislik) // 2

        # Resmi tuvalin merkezine yapıştır
        tuval.paste(yeniden_boyutlanmis, (x_offset, 0), yeniden_boyutlanmis)

        # Kaydedilecek dosyanın adını ayarla (Örn: 1.png, 45.png)
        cikti_adi = os.path.join(cikti_klasoru, f"{derece+1}.png")

        # Resmi kaydet
        tuval.save(cikti_adi)

        # Sadece ilerlemeyi görmek için her 45 derecede bir ekrana yazdır
        if derece % 45 == 0:
            print(f"{derece}. derece işlendi...")

    print(f"İşlem tamamlandı! 360 adet görsel '{cikti_klasoru}' klasörüne kaydedildi.")


# --- KULLANIM ---
# Girdi olarak kendi resminin adını yaz. Çıktılar "dönen_resimler" klasörüne kaydedilecek.
girdi_dosyasi = "ornek_resim.png"  # BURAYI KENDİ RESMİNİN ADIYLA DEĞİŞTİR
cikti_dosyasi = "donen_resimler"

donen_resim_olustur(girdi_dosyasi, cikti_dosyasi)