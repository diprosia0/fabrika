import os
os.system("clear")
SadıkHesap = {
    'ad': 'Sadık Turan',
    'hesapNo': '13245678',
    'bakiye': 3000,
    'ekHesap': 2000
}

AliHesap = {
    'ad': 'Ali Turan',
    'hesapNo': '12345678',
    'bakiye': 2000,
    'ekHesap': 1000
}
hesaplar = {
    "sadık": SadıkHesap,
    "ali": AliHesap
}
def paracek(hesap,tutar):
    if (hesap["bakiye"]+hesap["ekHesap"]<tutar):
        print("Bakiye yetersiz")
    elif(hesap["bakiye"]+hesap["ekHesap"]>=tutar and hesap["bakiye"]<tutar ):
        ekkullanim=tutar- hesap["bakiye"]
        devammi=int(input(f"{ekkullanim} TL ekhesaptan çekilecektir, onaylıyor musunuz?(1=evet 0=hayır): "))
        if(devammi==1):
            print("Başarıyla çekildi")
        else:
            print("İyi günler")
    else:
        print("Başarıyla çekildi")
hesap_ad=hesaplar[input("İsim girin: ").lower().strip()]
tutar=int(input("Kaç TL= "))
paracek(hesap_ad,tutar)
