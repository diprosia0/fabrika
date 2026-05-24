import cv2
import numpy as np
import time
import random
import os
os.system("clear")
class TeknofestAraci:
    w=1
    def __init__(self):
        # Aracın anlık durumunu tutan en kritik değişken (State)
        self.durum = "ARAMA_YAPIYOR" 
        print("Sistem başlatıldı. Otonom döngüye giriliyor...\n")
        self.kamera = cv2.VideoCapture(0)
        print("Kamera açılıyor... Çıkmak için ekrandayken 'q' tuşuna basın.")
    # Elinde kameraya göstereceğin karenin (örneğin bir post-it veya kutu) GERÇEK genişliği
    GERCEK_GENISLIK_CM = 11.0  

    # Kameranın lens yapısı (Macbook kameraları için tahmini bir değer, gerekirse bunu değiştir)
    ODAK_UZAKLIGI = 600        

    def mesafe_hesapla(self,gercek_genislik, odak_uzakligi, piksel_genisligi):
        # Formül: (Gerçek Boyut * Odak Uzaklığı) / Ekrandaki Piksel Boyutu
        return (gercek_genislik * odak_uzakligi) / piksel_genisligi

    def nesne_algılandı_mı(self):
        while True:
            ret, frame = self.kamera.read()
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
                        self.x, self.y, self.w, self.h = cv2.boundingRect(koseler)
                        
                        # Kare olup olmadığını doğrula (Genişlik ve Yükseklik birbirine yakınsa karedir)
                        en_boy_orani = float(self.w) / self.h
                        if 0.8 <= en_boy_orani <= 1.2:
                            self.lidar_mesafe_oku()
                            return True
                else:
                    return False

    # GERÇEKTE: Bu veri Lidar veya Ultrasonik sensörden (seri port üzerinden) gelir
    def lidar_mesafe_oku(self):
        mesafe = self.mesafe_hesapla(self.GERCEK_GENISLIK_CM, self.ODAK_UZAKLIGI, self.w) 

    def otonom_kontrol_dongusu(self):
        # Otonom araçların kalbi bu sonsuz döngüdür
        while True:
            # 1. ADIM: SENSÖRLERİ OKU
            hedef_goruldu_mu = self.nesne_algılandı_mı()
            mesafe = self.lidar_mesafe_oku()
            if(self.durum=="ARAMA_YAPIYOR"):
                if(hedef_goruldu_mu):
                    self.durum="HEDEFE_ILERLENIYOR"
                else:
                    print("ETRAF TARANIYOR")
            elif(self.durum=="HEDEFE_ILERLENIYOR"):
                if(mesafe>25):
                    print(f"Hedefe gidiliyor mesafe: {mesafe} cm")
                else:
                    self.durum="GOREV_YAPIYOR"
                    print("GOREV YAPIYOR")
            elif(self.durum=="GOREV_YAPIYOR"):
                time.sleep(1)
                print("Robot kol çalıştırıldı, parça alındı!")
                break
            time.sleep(2)


            # Eğer durum "ARAMA_YAPIYOR" ise:
            #    Hedef görülmediyse ekrana "Etraf taranıyor..." yazdır.
            #    Hedef görüldüyse self.durum = "HEDEFE_ILERLIYOR" yap ve "Hedef kilitlendi!" yazdır.

            # Eğer durum "HEDEFE_ILERLIYOR" ise:
            #    Eğer mesafe 15 cm'den büyükse: "Hedefe gidiliyor, mesafe: [mesafe] cm" yazdır.
            #    Eğer mesafe 15 cm veya daha altındaysa: self.durum = "GOREV_YAPIYOR" yap.

            # Eğer durum "GOREV_YAPIYOR" ise:
            #    Ekrana "Robot kol çalıştırıldı, parça alındı!" yazdır.
            #    break komutu ile döngüyü (yarışma parkurunu) bitir.

            # time.sleep(1) # Döngü saniyede 1 kez çalışsın (Gerçekte bu çok daha hızlıdır)

# Kodu Başlat
arac = TeknofestAraci()
arac.otonom_kontrol_dongusu()

