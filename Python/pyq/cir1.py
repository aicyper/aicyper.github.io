import turtle
screen = turtle.Screen()
t = turtle.Turtle()
t.speed(0)
t.pensize(3)

rings = [
    ("blue", -110, 40),
    ("black", 0, 40),
    ("red", 110, 40),
    ("yellow", -55, -25),
    ("green", 55, -25),
]

for color, x, y in rings:
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.pencolor(color) 
    t.circle(55)

turtle.done()