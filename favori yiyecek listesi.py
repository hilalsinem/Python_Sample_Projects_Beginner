print("🍕 Favori Yiyecek Listesi Programı! 🍔")

favori_yiyecekler = []  # Boş bir liste oluştur

for i in range(3):  # 3 defa kullanıcıdan giriş al
    yiyecek = input("Favori bir yiyecek gir: ")
    favori_yiyecekler.append(yiyecek)

print("\nSenin favori yiyeceklerin:")
for yiyecek in favori_yiyecekler:
    print("- " + yiyecek)