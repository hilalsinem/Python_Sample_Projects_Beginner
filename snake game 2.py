import turtle
import time
import random

# === Ekranı oluştur ===
ekran = turtle.Screen()
ekran.title("🐍 Yılan Oyunu")
ekran.bgcolor("black")
ekran.setup(width=600, height=600)
ekran.tracer(0)

# === Yılanın başı ===
kafa = turtle.Turtle()
kafa.shape("square")
kafa.color("green")
kafa.penup()
kafa.goto(0, 0)
kafa.direction = "stop"

kuyruklar = []  # Başta sadece kafa var
puan = 0
oyun_bitti = False

# === Skor ekranı ===
skor = turtle.Turtle()
skor.speed(0)
skor.color("white")
skor.penup()
skor.hideturtle()
skor.goto(0, 260)
skor.write("Puan: 0", align="center", font=("Arial", 20, "normal"))

# === Yem ===
yem = turtle.Turtle()
yem.shape("circle")
yem.color("red")
yem.penup()
yem.goto(100, 100)

# === Hareket fonksiyonu ===
def hareket_et():
    if kafa.direction == "up":
        kafa.sety(kafa.ycor() + 20)
    if kafa.direction == "down":
        kafa.sety(kafa.ycor() - 20)
    if kafa.direction == "left":
        kafa.setx(kafa.xcor() - 20)
    if kafa.direction == "right":
        kafa.setx(kafa.xcor() + 20)

# === Yön tuşları ===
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

# === Ana oyun döngüsü ===
while not oyun_bitti:
    ekran.update()
    time.sleep(0.1)
    hareket_et()

    # === Yemle çarpışma ===
    if kafa.distance(yem) < 20:
        yem.goto(random.randint(-280, 280), random.randint(-280, 280))

        # Yeni parça ekle
        yeni = turtle.Turtle()
        yeni.shape("square")
        yeni.color("lightgreen")
        yeni.penup()
        # Yeni parça nereye eklenecek?
       
        son = kuyruklar[-1]
    
        yeni.goto(son.xcor(), son.ycor())
        kuyruklar.append(yeni)

        # Skoru artır
        puan += 1
        skor.clear()
        skor.write(f"Puan: {puan}", align="center", font=("Arial", 20, "normal"))

    # === Kuyruğu takip ettir ===
    for i in range(len(kuyruklar)-1, 0,-1):
        x = kuyruklar[i-1].xcor()
        y = kuyruklar[i-1].ycor()
        kuyruklar[i].goto(x, y)
    if kuyruklar:
        kuyruklar[0].goto(kafa.xcor(), kafa.ycor())

    # === Duvarla çarpışma ===
    if abs(kafa.xcor()) > 290 or abs(kafa.ycor()) > 290:
        skor.clear()
        skor.write(f"💥 Duvara çarptın! Oyun bitti.", align="center", font=("Arial", 20, "normal"))
        oyun_bitti = True
    
        
    # === Kendi kuyruğuna çarpma ===
    for parca in kuyruklar[1:]:
        if parca.distance(kafa) < 20:
            skor.clear()
            skor.write(f"💥 Kendine çarptın! Oyun bitti.", align="center", font=("Arial", 20, "normal"))
            oyun_bitti = True
            break
turtle.done()

