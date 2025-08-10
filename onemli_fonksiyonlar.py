#bazı önemli fonksiyonlar

#string fonksiyonları
isim= "demir"
print(isim)
print(isim.upper())
print(isim.lower())
print(isim.capitalize())
print(isim.replace("e", "a"))

#liste fonksiyonları
liste=["defter","andaç","zeytin","kalem"]
print(liste)
liste.append("cetvel")
print(liste)
liste.remove("cetvel")
print(liste)
liste.sort()
print(liste)

#sözlük metotları
ogrenci = {
    "isim": "Hilal",
    "yas": 10
    }

telefon_rehberi={
    #keys	#values
    "isim": "Demir",
    "numara": "0537837948",
    "sifre": "demir123"
    }

print(telefon_rehberi.keys())
print(telefon_rehberi.values())

print(ogrenci.get("isim"))
print(ogrenci.keys())
print(ogrenci.values())