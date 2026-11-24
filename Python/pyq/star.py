import turtle

screen = turtle.Screen()
screen.setup(700, 600)
screen.bgcolor("midnightblue")
screen.title("Turtle 별 그리기")

t = turtle.Turtle()
t.shape("arrow")
t.speed(10)
t.pensize(1)
t.color("red", "blue")

t.penup()
t.goto(-10, 120)
t.pendown()

t.begin_fill()
for k in range(5):
    for i in range(5):
        t.forward(180)
        t.right(144)
    t.forward(10)

t.hideturtle()
screen.exitonclick()