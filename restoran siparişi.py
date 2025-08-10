# 🍔 Yemek Sipariş Sistemi

print("🍔 Restorana Hoş Geldiniz! 🍽")

toplam_fiyat = 0

while True:
    print("\nMenü:")
    print("1 - Hamburger (50 TL)")
    print("2 - Pizza (70 TL)")
    print("3 - Salata (30 TL)")
    
    siparis = input("Siparişinizi girin (Çıkmak için 'çıkış' yazın): ")

    if siparis == "1":
        toplam_fiyat += 50
        print("Hamburger eklendi! (50 TL)")
    elif siparis == "2":
        toplam_fiyat += 70
        print("Pizza eklendi! (70 TL)")
    elif siparis == "3":
        toplam_fiyat += 30
        print("Salata eklendi! (30 TL)")
    elif siparis == "çıkış":
        print("Toplam ödemeniz:", toplam_fiyat, "TL")
        print("Afiyet olsun! 🎉")
        break
    else:
        print("Geçersiz seçim! Lütfen menüdeki numaraları girin.")
