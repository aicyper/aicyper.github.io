import turtle

screen = turtle.Screen()
screen.setup(700, 600)
screen.title("Turtle 별 그리기")

t = turtle.Turtle()
for i in range(4):
    t.forward(100)
    t.left(90)
t.penup()
t.goto(120,0)
t.pendown()
for i in range(4):
    t.forward(100)
    t.left(90)

turtle.done()