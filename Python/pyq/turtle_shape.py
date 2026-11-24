import turtle

screen = turtle.Screen()       # 그래픽 화면 객체 생성
screen.title("Turtle 연습")    # 창 제목 지정
screen.setup(800, 600)         # 창 크기 지정

t = turtle.Turtle()            # 거북이 객체 생성
t.shape("turtle")              # 거북이 모양 지정
t.speed(4)                     # 그리기 속도 지정

t.forward(100)                 # 앞으로 100 이동
t.left(90)                     # 왼쪽으로 90도 회전
t.forward(100)

screen.mainloop()              # 창 이벤트 처리 유지

#==========================================================

import turtle

screen = turtle.Screen()
screen.setup(800, 500)
screen.title("Turtle Shape Gallery")
screen.bgcolor("white")

shapes = [
    "classic", "arrow", "turtle",
    "circle", "square", "triangle"
]

positions = [
    (-250, 120), (0, 120), (250, 120),
    (-250, -120), (0, -120), (250, -120)
]

for shape, pos in zip(shapes, positions):
    t2 = turtle.Turtle()

    t2.shape(shape)
    t2.shapesize(3, 3)
    t2.color("blue")
    t2.penup()
    t.goto(pos)

    # 이름 표시
    t2.goto(pos[0], pos[1] - 65)
    t2.pendown()
    t2.write(shape, align="center",
            font=("Arial", 16, "bold"))

    t2.penup()
    t2.goto(pos)

turtle.done()

#==========================================================

import turtle
t1 = turtle.Turtle()
t1.speed(3)

for i in range(4):
    t1.forward(120)  # 한 변 그리기
    t1.left(90)      # 90도 회전

t.penup
t.goto(0,-140)
t.pendown()

for i in renge(4):
    t1.forward(120)  # 한 변 그리기
    t1.left(120)      # 120도 회전

turtle.done()

#==========================================================

import turtle
t = turtle.Turtle()

t.color("navy", "skyblue")
t.begin_fill()

for i in range(4):
    t.forward(100)
    t.left(90)

t.end_fill()

#==========================================================

import turtle
t = turtle.Turtle()

t.circle(60)          # 반지름 60인 원
t.circle(60, 180)      # 반지름 60인 반원
t.circle(60, 90)       # 90도 호
t.circle(60, steps=6)  # 원을 6개 선분으로 근사

#==========================================================