# Notları saklamak için boş bir liste oluşturuyoruz
notlar = []

# Not ekleme fonksiyonu
def not_ekle():
    yeni_not = int(input("Eklemek istediğin not: "))
    notlar.append(yeni_not)
    print(f"{yeni_not} eklendi.")

# Not silme fonksiyonu
def not_cikar():
    if len(notlar) == 0:
        print("Listede hiç not yok.")
        return

    silinecek = int(input("Hangi notu silmek istersin?: "))
    if silinecek in notlar:
        notlar.remove(silinecek)
        print(f"{silinecek} listeden çıkarıldı.")
    else:
        print("Bu not listede yok.")

# Ortalama hesaplama fonksiyonu
def ortalama_goster():
    if len(notlar) == 0:
        print("Hiç not yok.")
    else:
        ort = sum(notlar) / len(notlar)
        print("📊 Notların ortalaması:", ort)

# Ana menü
print("🎓 Not Takip Sistemi'ne Hoş Geldin!")
print("Komutlar: ekle | sil | ortalama | çık")

# Sonsuz döngü ile kullanıcıdan komut alınır
while True:
    komut = input("\nKomut gir: ").lower()

    if komut == "ekle":
        not_ekle()
    elif komut == "sil":
        not_cikar()
    elif komut == "ortalama":
        ortalama_goster()
    elif komut == "çık":
        print("Görüşmek üzere! 👋")
        break
    else:
        print("Geçersiz komut. Lütfen tekrar dene.")
