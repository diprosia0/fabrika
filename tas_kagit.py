import os
os.system("clear")
import random
options=["taş","kağıt","makas"]
pcpuan=0
userpuan=0
while pcpuan<3 and userpuan<3:
    bilgisayar=random.choice(options)
    user=input("taş kağıt makas? ").replace("1","taş").replace("2","kağıt").replace("3","makas")

    if(bilgisayar=="taş" and user=="makas" or bilgisayar=="kağıt"
        and user=="taş" or bilgisayar=="makas" and user=="kağıt"):
        print(f"Sen {user} yaptın ben {bilgisayar} ben kazandım ")
        pcpuan+=1

    elif(bilgisayar=="taş" and user=="kağıt" or bilgisayar=="makas" and user=="taş"
          or bilgisayar=="kağıt" and user=="makas"):
        print(f"Sen {user} yaptın ben {bilgisayar} sen kazandın ")
        userpuan+=1

    elif(bilgisayar==user):
        print(f"Sen {user} yaptın ben {bilgisayar} berabere! ")
    else:
        print("Yanlış tuşlama")
if(pcpuan<userpuan):
    print(f"Sen {userpuan} maç kazandın ben {pcpuan} sen kazandın")
else:
    print(f"Sen {userpuan} maç kazandın ben {pcpuan} ben kazandım")
