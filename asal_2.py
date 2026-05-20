import os
os.system("clear")
def asal_mi(a):
    if(a<2):
        return False
    else:
        for i in range(2,a):
           if (a%i==0):
               return False
        
        return True
asallar=[]
def aradaki_asallar(x,y):
    for i in range(x,y):
        if(asal_mi(i)):
            asallar.append(i)
    print(f"Aradaki asal sayılar: {asallar}")
x=int(input("Başlangıç sayısını girniz: "))
y=int(input("Bitiş sayısını giriniz: "))
aradaki_asallar(x,y)


                


