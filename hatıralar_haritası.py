import turtle
import os

# === Ekranı oluştur ===
ekran = turtle.Screen()
ekran.title("🗺️ Hatıralar Haritası")
ekran.bgcolor("lightyellow")
ekran.setup(width=800, height=600)

# === Kalem (nokta çizen turtle) ===
kalem = turtle.Turtle()
kalem.hideturtle()
kalem.penup()
kalem.speed(0)

# === Mesaj yazısı ===
mesaj = turtle.Turtle()
mesaj.hideturtle()
mesaj.penup()
mesaj.goto(0, 260)

# === Dosya yolu ===
dosya_adi = "hatiralar.txt"

# === Önceden kaydedilmiş anıları yükle ===
if os.path.exists(dosya_adi):
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        for satir in dosya:
            parcalar = satir.strip().split(" | ")
            x = int(parcalar[0])
            y = int(parcalar[1])
            yazi = parcalar[2]

            kalem.goto(x, y)
            kalem.dot(15, "gold")
            kalem.write(yazi, align="left", font=("Arial", 10, "normal"))

# === Tıklama olayı ===
def tikla(x, y):
    kalem.goto(x, y)
    kalem.dot(15, "red")

    # Kullanıcıdan hatıra al
    anı = ekran.textinput("Hatıranı Gir", "Burada ne olmuştu?")

    if anı:
        kalem.write(anı, align="left", font=("Arial", 10, "normal"))

        # Dosyaya kaydet
        with open(dosya_adi, "a", encoding="utf-8") as dosya:
            dosya.write(f"{int(x)} | {int(y)} | {anı}\n")

# === Fare tıklamasını dinle ===
ekran.onclick(tikla)

# === Ekranı açık tut ===
ekran.mainloop()
