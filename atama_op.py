import os
os.system("clear")
x,y,z=2,5,10
numbers=2,5,7,10,6
s1=int(input("Bir sayı giriniz= "))
s2=int(input("2. Sayıyı giriniz= "))
fark=s1*s2-(x+y+z)
k_b=y%x
mod=(x+y+z)%3
us=y**x
x,*y,z=numbers
kup=z**3
toplam=sum(numbers)
print(f"1: {fark}\n 2: {k_b}\n 3: {mod}\n 4: {us}\n 5:{kup}\n 6:{toplam}")

