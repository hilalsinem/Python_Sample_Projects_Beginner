import turtle

ekran = turtle.Screen()
ekran.title("Hayalimdeki Bahçe")
ekran.bgcolor("lightgreen")

kalem = turtle.Turtle()
kalem.hideturtle()
kalem.penup()

def bahce_ekle(x, y):
    bitki = ekran.textinput("Ne ekmek istersin?", "Örn: Gül, Ağaç, Domates").lower()
    if bitki:
        kalem.goto(x, y)
        if bitki == "gül":
            kalem.dot(20, "green")
            kalem.write(bitki, align="left", font=("Arial", 10, "normal"))

ekran.onclick(bahce_ekle)
ekran.mainloop()
