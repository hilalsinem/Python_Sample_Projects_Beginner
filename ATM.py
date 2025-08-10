# 🏦 ATM Simülasyonu

print("🏦 ATM'ye Hoş Geldiniz! 🏦")

bakiye = 1000  # Başlangıç bakiyesi

while True:
    print("\n1 - Bakiye Sorgula")
    print("2 - Para Yatır")
    print("3 - Para Çek")
    print("4 - Çıkış Yap")
    secim = input("Seçiminiz: ")

    if secim == "1":
        print("Hesabınızda", bakiye, "TL var.")
    elif secim == "2":
        miktar = int(input("Yatırılacak miktarı girin: "))
        bakiye += miktar
        print("Yeni bakiyeniz:", bakiye, "TL")
    elif secim == "3":
        miktar = int(input("Çekmek istediğiniz miktarı girin: "))
        if miktar > bakiye:
            print("Yetersiz bakiye!")
        else:
            bakiye -= miktar
            print("Yeni bakiyeniz:", bakiye, "TL")
    elif secim == "4":
        print("Çıkış yapılıyor... Güle güle! 👋")
        break
    else:
        print("Geçersiz seçim! Lütfen tekrar deneyin.")
