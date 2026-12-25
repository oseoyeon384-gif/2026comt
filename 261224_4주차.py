import turtle

t = turtle.Turtle()
t.speed(800)


def box(x, y, w, h, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.forward(w)
    t.left(90)
    t.forward(h)
    t.left(90)
    t.forward(w)
    t.left(90)
    t.forward(h)
    t.left(90)
    t.end_fill()

def tri(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.forward(size)
    t.left(120)
    t.forward(size)
    t.left(120)
    t.forward(size)
    t.left(120)
    t.end_fill()

def house(x, y, wall, roof, window):
    box(x, y, 80, 90, wall)
    tri(x, y + 90, 80, roof)
    box(x + 20, y + 45, 40, 28, window)

def tree(x, y, color):
    box(x + 30, y, 40, 60, "peru")
    tri(x, y + 60, 100, color)
    tri(x + 10, y + 110, 80, color)


def car(x, y, color):
    box(x, y, 110, 35, color)
    box(x + 28, y + 35, 52, 25, color)
    t.fillcolor("gray")
    t.penup()
    t.goto(x + 28, y - 12)
    t.pendown()
    t.begin_fill()
    t.circle(12)
    t.end_fill()
    t.penup()
    t.goto(x + 82, y - 12)
    t.pendown()
    t.begin_fill()
    t.circle(12)
    t.end_fill()


box(-420, -200, 850, 105, "lightgray")

tree(-430, -95, "yellowgreen")
house(-325, -95, "mediumpurple", "orange", "lightblue")
house(-225, -95, "lightblue", "darkblue", "white")
house(-125, -95, "royalblue", "crimson", "violet")
house(70, -95, "royalblue", "yellow", "violet")
house(150, -95, "lightgray", "crimson", "lightblue")
tree(-25, -95, "yellowgreen")
tree(335, -95, "forestgreen")

car(-200, -170, "blue")
car(75, -170, "lavender")

t.hideturtle()
turtle.done()