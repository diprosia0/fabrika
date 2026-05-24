# Akıllı Fabrika - Ana Kontrol Dosyası
import os
import time
os.system("clear")
class OtonomArac:
    # __init__ fonksiyonu aracın fabrikadan çıkış (başlangıç) ayarlarıdır.
    def __init__(self):
        self.durum = "Bekliyor"
        self.hiz = 0
        self.kamera_acik_mi = False
        print("Sistem Mesajı: Otonom Araç başarıyla başlatıldı!")

    # Aracın yapabileceği eylemleri (metodları) tanımlıyoruz:
    def ilerle(self, hedef_hiz):
        self.hiz = hedef_hiz
        self.durum = "Hareket Halinde"
        print(f"Araç {self.hiz} hızıyla ileri doğru gidiyor...")

    def dur(self):
        self.hiz = 0
        self.durum = "Acil Durdurma (E-STOP)"
        print("DİKKAT: Araç tamamen durduruldu!")

    def kamera_ac(self):
        self.kamera_acik_mi = True
        print("Kamera aktif. Görüntü işleme bekleniyor...")
class Robotkol:
    def __init__(self):
        self.konum=0
        self.kavra=False
        print("Robot kol başarıyla başlatıldı")
    def parca_al(self,parca_konum):
        self.konum=parca_konum
        time.sleep(2)
        self.kavra=True
        print("Parça alınıyor")
    def parca_birak(self):
        self.kavra=False


# --- KODUN ÇALIŞMA KISMI ---

# 1. Aracımızı "teknofest_araci" adıyla üretiyoruz (Nesne oluşturma)
teknofest_araci = OtonomArac()

# 2. Araca komutlar veriyoruz
teknofest_araci.kamera_ac()
teknofest_araci.ilerle(50)
teknofest_araci.dur()
#3. robot kol
kol=Robotkol()
kol.parca_al(50)
