import os
os.system("clear")
def bolenler(a):
    bolenler=[]
    for i in range(1,a):
        if(i not in bolenler and a%i==0):
            bolenler.append(i)
    return bolenler
b=int(input("Sayı giriniz: "))
print(bolenler(b))
