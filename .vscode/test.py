import os
os.system("clear")
# numbers = [5, 12, 7, 18, 3, 12, 7]
# tekrarsiz=sorted({x for x in numbers if x>10})
# print(tekrarsiz)


# def safe_average(lst):
#     ort=sum(lst)
#     return ort
# a=int(input("Sayıları giriniz"))
# safe_average(a).get()
people = [
    {"name": "Ali", "age": 17},
    {"name": "Ayşe", "age": 19},
    {"name": "Mehmet", "age": 17},
    {"name": "Zeynep", "age": 20}
]

result = {}

for p in people:
    age = p["age"]
    result[age] = result.get(age,0) +1

print(result)