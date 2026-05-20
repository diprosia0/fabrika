import os
os.system("clear")
names = ['Ali', 'Yağmur', 'Hakan', 'Deniz']
years = [1998, 2000, 1998, 1987]
names.append("Cenk")
names.insert(0,"Sena")
# names.remove("Deniz")
print(names.index("Deniz"))
if("Ali" in names):
    print("listede")
else:
    print("değil")
names.sort()
years.sort()
print(names)
print(years)
str="chevrolet,dacia"
a=str.split(',')
print(a[1])
biggest=years[-1]
smallest=years[0]
print(smallest," ", biggest)
print(years.count(1998))
years.clear()
print(years)
# names= names[::-1]
# print(names)
markalar=input("Marka giriniz: ").split()
print(markalar[2])