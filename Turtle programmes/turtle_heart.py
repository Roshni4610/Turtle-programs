import turtle
import math

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")

# Turtle setup
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.color("deeppink")

# Function to get heart coordinates
def heart_curve(t):
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    return x * 10, y * 10  # Scale the heart

# Draw lines from center to heart perimeter
for angle in range(0, 360, 2):
    t = math.radians(angle)
    x, y = heart_curve(t)
    pen.penup()
    pen.goto(0, 0)
    pen.pendown()
    pen.goto(x, y)

# Keep the window open
turtle.done()
