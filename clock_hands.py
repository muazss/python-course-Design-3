"""Moving clock hands."""
import turtle

def make_hand(length, width, color):
    hand = turtle.Turtle(visible=False)
    hand.speed(0)
    hand.color(color)
    hand.pensize(width)
    hand.penup()
    hand.goto(0, 0)
    hand.showturtle()
    return hand, length

def draw_hand(item, angle):
    hand, length = item
    hand.clear()
    hand.penup()
    hand.goto(0, 0)
    hand.setheading(90 - angle)
    hand.pendown()
    hand.forward(length)
    hand.penup()
    hand.hideturtle()
