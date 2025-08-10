rehber = {}

isim = input("İsim gir: ")
numara = input("Telefon numarası gir: ")

rehber[isim] = numara

sorgu = input("Kimin numarasını görmek istersin? ")
print(f"{sorgu}: {rehber.get(sorgu, 'Bulunamadı')}")