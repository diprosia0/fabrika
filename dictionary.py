import os
os.system("clear")
no_in=input("öğrenci no giriniz: ")
ad_in=input("İsim giriniz: ")
soy_in=input("Soyad giriniz")
cep_no=input("Cep numarası giriniz")
# no_in2=input("öğrenci no giriniz: ")
# ad_in2=input("İsim giriniz: ")
# soy_in2=input("Soyad giriniz")
# cep_no2=input("Cep numarası giriniz")
ogrenciler={}

ogrenciler[no_in]= {
    "ad": ad_in,
    "soyad": soy_in,
    "telefon": cep_no 
}
# ogrenciler[no_in2]= {
#     "ad": ad_in2,
#     "soyad": soy_in2,
#     "telefon": cep_no2 
# }
a=input("Öğrenci no giriniz: ")
print(ogrenciler[a])
# if(a==no_in):
#     print(ogrenci.values())
# else:
#     print(ogrenci1.values())

