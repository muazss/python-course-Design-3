"""Static clock face."""
import turtle

def face():
    pen = turtle.Turtle(visible=False)
    pen.speed(0)
    pen.penup()
    pen.goto(0, -200)
    pen.pendown()
    pen.pensize(3)
    pen.circle(200)
    pen.penup()
    for i in range(60):
        pen.goto(0, 0)
        pen.setheading(90 - i * 6)
        pen.forward(180 if i % 5 == 0 else 190)
        pen.pensize(3 if i % 5 == 0 else 1)
        pen.pendown()
        pen.forward(15 if i % 5 == 0 else 5)
        pen.penup()
        if i % 5 == 0:
            pen.goto(0, 0)
            pen.forward(157)
            pen.goto(pen.xcor(), pen.ycor() - 8)
            pen.write(str(i // 5 or 12), align="center", font=("Arial", 13, "bold"))
