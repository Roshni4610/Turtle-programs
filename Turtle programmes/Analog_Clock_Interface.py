# # Analog Clock Interface(Static)
#
# import turtle
#
# t = turtle.Turtle()
# t.speed(0)
#
# # Draw clock face
# t.penup()
# t.goto(0, -150)
# t.pendown()
# t.circle(150)
#
# # Draw hour marks
# for i in range(12):
#     t.penup()
#     t.goto(0, 0)
#     t.setheading(-30 * i + 90)
#     t.forward(120)
#     t.pendown()
#     t.forward(10)
#
# t.hideturtle()
# turtle.done()


# colour clock

import turtle
import time
import math

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Unique Roman Numeral Clock")
screen.setup(width=600, height=600)

# Main turtle
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(3)
t.color("white")

# Draw clock face with Roman numerals
def draw_face():
    t.penup()
    t.goto(0, -250)
    t.pendown()
    t.pencolor("cyan")
    t.circle(250)

    # Roman numerals
    numerals = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    t.pencolor("white")
    for i, numeral in enumerate(numerals):
        angle = i * 30
        t.penup()
        t.goto(0, 0)
        t.setheading(90 - angle)
        t.forward(210)
        t.write(numeral, align="center", font=("Arial", 18, "bold"))

# Create hands
sec_hand = turtle.Turtle()
sec_hand.hideturtle()
sec_hand.speed(0)
sec_hand.pensize(1)
sec_hand.color("red")

min_hand = turtle.Turtle()
min_hand.hideturtle()
min_hand.speed(0)
min_hand.pensize(3)
min_hand.color("yellow")

hour_hand = turtle.Turtle()
hour_hand.hideturtle()
hour_hand.speed(0)
hour_hand.pensize(5)
hour_hand.color("white")

# Draw hand function
def draw_hand(turt, length, angle):
    turt.penup()
    turt.goto(0, 0)
    turt.setheading(90 - angle)
    turt.pendown()
    turt.forward(length)

# Update clock
def update():
    sec_hand.clear()
    min_hand.clear()
    hour_hand.clear()

    h = time.localtime().tm_hour % 12
    m = time.localtime().tm_min
    s = time.localtime().tm_sec

    sec_angle = s * 6
    min_angle = m * 6 + s * 0.1
    hour_angle = h * 30 + m * 0.5

    draw_hand(hour_hand, 120, hour_angle)
    draw_hand(min_hand, 180, min_angle)
    draw_hand(sec_hand, 200, sec_angle)

    screen.update()
    screen.ontimer(update, 1000)

# Main
screen.tracer(False)
draw_face()
update()
turtle.done()
