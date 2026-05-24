import time
import random

class TeknofestAraci:
    def __init__(self):
        # Aracın anlık durumunu tutan en kritik değişken (State)
        self.durum = "ARAMA_YAPIYOR" 
        print("Sistem başlatıldı. Otonom döngüye giriliyor...\n")

    # GERÇEKTE: Bu veri OpenCV (YOLO) görüntü işlemeden gelir
    def kamera_veri_oku(self):
        # %30 ihtimalle hedefi bulur
        if random.randint(1, 100) > 70:
            return True 
        return False

    # GERÇEKTE: Bu veri Lidar veya Ultrasonik sensörden (seri port üzerinden) gelir
    def lidar_mesafe_oku(self):
        # 5 ile 50 cm arası rastgele mesafe döndürür
        return random.randint(5, 50) 

    def otonom_kontrol_dongusu(self):
        # Otonom araçların kalbi bu sonsuz döngüdür
        while True:
            # 1. ADIM: SENSÖRLERİ OKU
            hedef_goruldu_mu = self.kamera_veri_oku()
            mesafe = self.lidar_mesafe_oku()
            if(self.durum=="ARAMA_YAPIYOR"):
                if(hedef_goruldu_mu):
                    self.durum="HEDEFE_ILERLENIYOR"
                else:
                    print("ETRAF TARANIYOR")
            elif(self.durum=="HEDEFE_ILERLENIYOR"):
                if(mesafe>15):
                    print(f"Hedefe gidiliyor mesafe: {mesafe} cm")
                else:
                    self.durum="GOREV_YAPIYOR"
            elif(self.durum=="GOREV_YAPIYOR"):
                print("Robot kol çalıştırıldı, parça alındı!")
                break


            # Eğer durum "ARAMA_YAPIYOR" ise:
            #    Hedef görülmediyse ekrana "Etraf taranıyor..." yazdır.
            #    Hedef görüldüyse self.durum = "HEDEFE_ILERLIYOR" yap ve "Hedef kilitlendi!" yazdır.

            # Eğer durum "HEDEFE_ILERLIYOR" ise:
            #    Eğer mesafe 15 cm'den büyükse: "Hedefe gidiliyor, mesafe: [mesafe] cm" yazdır.
            #    Eğer mesafe 15 cm veya daha altındaysa: self.durum = "GOREV_YAPIYOR" yap.

            # Eğer durum "GOREV_YAPIYOR" ise:
            #    Ekrana "Robot kol çalıştırıldı, parça alındı!" yazdır.
            #    break komutu ile döngüyü (yarışma parkurunu) bitir.

            time.sleep(1) # Döngü saniyede 1 kez çalışsın (Gerçekte bu çok daha hızlıdır)

# Kodu Başlat
arac = TeknofestAraci()
arac.otonom_kontrol_dongusu()