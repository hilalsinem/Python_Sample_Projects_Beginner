print("Hesap Makinemiz")
print("***************")

birinci_sayi= int(input("Birinci sayıyı gir "))
ikinci_sayi= int(input("İkinci sayıyı gir "))
deneme = input("Hangi işlemi yapmak istiyorsunuz?")

if deneme == "toplama":
    toplam = birinci_sayi + ikinci_sayi
    print("Sayıların Toplamı: ", toplam)

#çıkartma = birinci_sayi - ikinci_sayi
#print("Sayıların Farkı: ", çıkartma)

#çarpım = birinci_sayi * ikinci_sayi
#print("Sayıların Çarpımı: ", çarpım)

#bölüm = birinci_sayi // ikinci_sayi
#print("Sayıların Bölümü: ", bölüm)