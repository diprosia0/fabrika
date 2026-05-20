import os
os.system("clear")
sayi=int(input("Sayı giriniz"))
a=True
for bolen in range(2,sayi):
    if(sayi%bolen==0 ):
        print("sayı asal değil")
        a=False
        break
    
if(a):
    print("asaldır")

