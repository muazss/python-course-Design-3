"""Run the live analog and digital clock."""
import turtle
from datetime import datetime
from clock_face import face
from clock_hands import make_hand, draw_hand
from clock_logic import hand_angles, date_label

def main():
    screen = turtle.Screen()
    screen.setup(560, 560)
    screen.title("Live Clock")
    screen.bgcolor("white")
    screen.tracer(0)
    face()
    hands = [make_hand(95, 7, "black"), make_hand(135, 5, "blue"),
             make_hand(170, 2, "red")]
    label = turtle.Turtle(visible=False)
    label.penup()
    def tick():
        now = datetime.now()
        for hand, angle in zip(hands, hand_angles(now)):
            draw_hand(hand, angle)
        label.clear()
        label.goto(0, -65)
        label.write(now.strftime("%H:%M:%S"), align="center", font=("Arial", 14, "bold"))
        label.goto(0, -240)
        label.write(date_label(now), align="center", font=("Arial", 12, "normal"))
        screen.update()
        screen.ontimer(tick, 200)
    tick()
    turtle.mainloop()

if __name__ == "__main__":
    main()
