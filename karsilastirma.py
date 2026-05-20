import os
os.system("clear")
# x=float(input(" Vize1 Giriniz: "))
# y=float(input("Vize2 girniz"))
# z=float(input("Final notunu giriniz"))
# not0 =( x+y)/2*0.6+z*0.4
# print(not0)
# if(not0>=50 and z>=50 or z>=70):
#     print("Geçti")
# else:
#     print("Kaldı")

#*****************************

# mail="ymtturko"
# password="12345"
# mail1=input("Mail adresi giriniz: ")
# password1=input("Şifre girin: ")
# if(mail==mail1 and password1==password):
#     print("Giriş başarılı")
# else:
#     print("Kullanıcı adı ve şifre eşleşmiyor")

#*************************
kilo=float(input("Kilonuzu girin: "))
boy=float(input("Kaç cm: "))
kilo_indeks=kilo/boy**2
print(kilo_indeks)
if(kilo_indeks<18.4):
    print("zayıf")
elif(18.5<kilo_indeks<24.9):
    print("Normal")
elif(25<kilo_indeks):
    print("Fazla kilolu")
