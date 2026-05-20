import os
os.system("clear")
import random
hak=int(input("Kaç tahmin hakkın olsun: "))
sayim=0
print("Hadi, sayıyı tuttum!")
rastgele=random.randint(1,10)
while(hak>sayim):
    tahmin=int(input("Tahminini gir: "))
    if(tahmin==rastgele):
        puan=(hak-(sayim+1))/hak*100
        print(f"Doğru tahmin, Tebrikler! 100 üzerinden puanın: {puan}")
        break
    elif(tahmin<rastgele):
        print("Biraz yukarı çık")
    elif(tahmin>rastgele):
        print ("Biraz aşağı in")
    sayim+=1
if(tahmin!=rastgele):
    print(f"Tahminlerin başarısız, tuttuğum sayı: {rastgele}")

