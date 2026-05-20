import os
os.system("clear")
while (True):
    r=float(input ("Dairenin yarıçapını giriniz: "))
    pi=3.14
    area= pi * r**2
    perimeter= 2* (pi* r)
    print("Dairenin alanı= ",area,"Dairenin çevresi= ",perimeter)
    if r == -1:
        break
    print(type(r),"bitti")