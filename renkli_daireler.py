import turtle
import random

kalem = turtle.Turtle()
ekran = turtle.Screen()
ekran.bgcolor("black")
kalem.speed(0)

renkler = ["red", "orange", "yellow", "green", "blue", "purple", "white"]

for i in range(100):
    kalem.color(random.choice(renkler))
    kalem.circle(150)
    kalem.left(10)

turtle.done()
