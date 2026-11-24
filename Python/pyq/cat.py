import turtle

screen = turtle.Screen()
screen.title("귀여운 고양이")
screen.bgcolor("#f4f0ff")

cat = turtle.Turtle()
cat.speed(6)
cat.pensize(3)
cat.color("black", "#d8a65f")


def move(x, y):
    cat.penup()
    cat.goto(x, y)
    cat.pendown()


def circle(x, y, radius):
    move(x, y - radius)
    cat.setheading(0)
    cat.circle(radius)


# 얼굴
circle(0, 40, 110)

# 왼쪽 귀
move(-90, 120)
cat.begin_fill()
cat.goto(-115, 210)
cat.goto(-45, 155)
cat.goto(-90, 120)
cat.end_fill()

# 오른쪽 귀
move(90, 120)
cat.begin_fill()
cat.goto(115, 210)
cat.goto(45, 155)
cat.goto(90, 120)
cat.end_fill()

# 눈
circle(-45, 70, 10)
circle(45, 70, 10)

# 코
move(0, 35)
cat.setheading(0)
cat.begin_fill()
cat.color("black", "#f18b93")
cat.goto(-12, 20)
cat.goto(12, 20)
cat.goto(0, 35)
cat.end_fill()

# 입
cat.color("black")
move(0, 20)
cat.setheading(-55)
cat.circle(18, 110)
move(0, 20)
cat.setheading(-125)
cat.circle(-18, 110)

# 수염
for y in (30, 5, -20):
    move(-35, y)
    cat.setheading(170)
    cat.forward(100)
    move(35, y)
    cat.setheading(10)
    cat.forward(100)

cat.hideturtle()
turtle.done()
