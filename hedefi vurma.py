import turtle
import random

puan = 0
ekran = turtle.Screen()
ekran.title("Hedef Vurma Oyunu")
ekran.bgcolor("lightblue")

hedef = turtle.Turtle()
hedef.penup()
hedef.shape("circle")
hedef.color("red")

skor = turtle.Turtle()
skor.hideturtle()
skor.penup()
skor.goto(-300, 250)
skor.write(f"Puan: {puan}", font=("Arial", 14, "bold"))

def yeni_hedef():
    x = random.randint(-300, 300)
    y = random.randint(-250, 250)
    hedef.goto(x, y)

def vur(x, y):
    global puan
    if hedef.distance(x, y) < 20:
        puan += 1
        skor.clear()
        skor.write(f"Puan: {puan}", font=("Arial", 14, "bold"))
        yeni_hedef()

yeni_hedef()
ekran.onclick(vur)
ekran.mainloop()
