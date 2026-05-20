import os
os.system("clear")
# x=0
# while (x<22):
#     if (x%2==1):
#         print(x)
#     x+=1


# baslangic=int(input("Başlangıç= "))
# bitis=int(input("bitis= "))
# for i in range(baslangic,bitis):
#     print(i)


# for i in range(100,0,-1):
#     print(i)
sayi=int(input("kaç ürün gireceksiniz"))
count=0
liste={}
while(count<sayi):
    isim=input("Ürün adı girin= ")
    tutar=input("Kaç TL= ")
    liste[isim]=tutar
    count+=1
print(liste)

