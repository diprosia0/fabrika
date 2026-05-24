import cv2
import numpy as np

# --- 1. MÜHENDİSLİK REFERANSLARI (KALİBRASYON) ---
# Elinde kameraya göstereceğin karenin (örneğin bir post-it veya kutu) GERÇEK genişliği
GERCEK_GENISLIK_CM = 11.0  

# Kameranın lens yapısı (Macbook kameraları için tahmini bir değer, gerekirse bunu değiştir)
ODAK_UZAKLIGI = 600        

def mesafe_hesapla(gercek_genislik, odak_uzakligi, piksel_genisligi):
    # Formül: (Gerçek Boyut * Odak Uzaklığı) / Ekrandaki Piksel Boyutu
    return (gercek_genislik * odak_uzakligi) / piksel_genisligi


# --- 2. KAMERAYI BAŞLATMA ---
# '0' genelde bilgisayarın kendi dahili kamerasıdır. Harici kamera için '1' yapabilirsin.
kamera = cv2.VideoCapture(0)
print("Kamera açılıyor... Çıkmak için ekrandayken 'q' tuşuna basın.")

while True:
    ret, frame = kamera.read()
    if not ret:
        print("Kameradan görüntü alınamadı!")
        break

    # Görüntüyü griye çevir ve bulanıklaştır (Arka plandaki gereksiz detayları silmek için)
    gri = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    bulanik = cv2.GaussianBlur(gri, (5, 5), 0)
    
    # Kenarları tespit et (Sadece nesnelerin dış hatlarını bırakır)
    kenarlar = cv2.Canny(bulanik, 50, 150)
    
    # Ekranda çizili kalan o hatları (konturları) bul
    konturlar, _ = cv2.findContours(kenarlar, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    for kontur in konturlar:
        # Sadece 1000 pikselden büyük olan şeylere bak (Ufak tefek lekeleri yoksay)
        if cv2.contourArea(kontur) > 1000:
            # Şeklin köşelerini çıkar
            epsilon = 0.02 * cv2.arcLength(kontur, True)
            koseler = cv2.approxPolyDP(kontur, epsilon, True)

            # Eğer tam 4 köşe bulduysak (Bu bir dikdörtgen veya karedir)
            if len(koseler) == 4:
                # Şeklin ekrandaki başlangıç noktasını (x,y), genişliğini (w) ve yüksekliğini (h) al
                x, y, w, h = cv2.boundingRect(koseler)
                
                # Kare olup olmadığını doğrula (Genişlik ve Yükseklik birbirine yakınsa karedir)
                en_boy_orani = float(w) / h
                if 0.8 <= en_boy_orani <= 1.2:
                    
                    # 3. ADIM: MESAFEYİ HESAPLA
                    mesafe = mesafe_hesapla(GERCEK_GENISLIK_CM, ODAK_UZAKLIGI, w)
                    
                    # Ekrana yeşil bir çerçeve çiz
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
                    
                    # Çerçevenin üzerine yazıları yaz
                    cv2.putText(frame, "KARE BULUNDU", (x, y - 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    cv2.putText(frame, f"Uzaklik: {int(mesafe)} cm", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

    # İşlenmiş görüntüyü ekranda göster
    cv2.imshow("Otonom Arac - Gorev Kamerasi", frame)

    # Döngüden çıkmak için 'q' tuşuna basılmasını bekle
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Program bittiğinde kamerayı serbest bırak ve pencereleri temizle
kamera.release()
cv2.destroyAllWindows()