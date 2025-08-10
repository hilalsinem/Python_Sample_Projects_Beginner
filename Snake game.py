import turtle
import time
import random

# Ekranı oluştur
ekran = turtle.Screen()
ekran.title("🐍 Yılan Oyunu")
ekran.bgcolor("black")
ekran.setup(width=600, height=600)
ekran.tracer(0)  # animasyon gecikmesini kaldırır

# Yılanın başı
kafa = turtle.Turtle()
kafa.shape("square")
kafa.color("green")
kafa.penup()
kafa.goto(0, 0)
kafa.direction = "stop"

# Ana döngüde ekran güncellensin diye
def hareket_et():
    if kafa.direction == "up":
        y = kafa.ycor()
        kafa.sety(y + 20)
    if kafa.direction == "down":
        y = kafa.ycor()
        kafa.sety(y - 20)
    if kafa.direction == "left":
        x = kafa.xcor()
        kafa.setx(x - 20)
    if kafa.direction == "right":
        x = kafa.xcor()
        kafa.setx(x + 20)
        
        
# Tuşlarla yön belirleme
def yukari():
    if kafa.direction != "down":
        kafa.direction = "up"
def asagi():
    if kafa.direction != "up":
        kafa.direction = "down"
def sola():
    if kafa.direction != "right":
        kafa.direction = "left"
def saga():
    if kafa.direction != "left":
        kafa.direction = "right"

ekran.listen()
ekran.onkeypress(yukari, "Up")
ekran.onkeypress(asagi, "Down")
ekran.onkeypress(sola, "Left")
ekran.onkeypress(saga, "Right")


# Yem objesi
yem = turtle.Turtle()
yem.shape("circle")
yem.color("red")
yem.penup()
yem.goto(100, 100)

kuyruklar = []
puan = 0


skor = turtle.Turtle()
skor.speed(0)
skor.color("white")
skor.penup()
skor.hideturtle()
skor.goto(0, 260)
skor.write("Puan: 0", align="center", font=("Arial", 20, "normal"))


oyun_bitti = False
while not oyun_bitti:
    ekran.update()
    time.sleep(0.1)
    hareket_et()

    # Yemle çarpışma
        # Yemle çarpışma
    if kafa.distance(yem) < 20:
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        yem.goto(x, y)

        # Kuyruğa yeni parça ekle
        yeni_parca = turtle.Turtle()
        yeni_parca.shape("square")
        yeni_parca.color("lightgreen")
        yeni_parca.penup()
        kuyruklar.append(yeni_parca)

        # PUANI ARTIR ve YAZIYI GÜNCELLE
        puan += 1
        skor.clear()
        skor.write(f"Puan: {puan}", align="center", font=("Arial", 20, "normal"))
    # Kuyruğu takip ettir
    for i in range(len(kuyruklar)-1, 0, -1):
        x = kuyruklar[i-1].xcor()
        y = kuyruklar[i-1].ycor()
        kuyruklar[i].goto(x, y)

    if len(kuyruklar) > 0:
        x = kafa.xcor()
        y = kafa.ycor()
        kuyruklar[0].goto(x, y)

    # Duvarla çarpışma
        if abs(kafa.xcor()) > 290 or abs(kafa.ycor()) > 290:
            print("💥 Duvara çarptın! Oyun bitti.")
            oyun_bitti = True


    # Kuyrukla çarpışma
    for parca in kuyruklar:
        if parca.distance(kafa) < 20:
            print("💥 Kendi kuyruğuna çarptın! Oyun bitti.")
            oyun_bitti = True
            break