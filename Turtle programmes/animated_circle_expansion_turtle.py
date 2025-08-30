# Animated circle expansion turtle

import turtle
import random

# Set up the turtle
t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")
turtle.colormode(255)  # To use RGB 0–255

# Function to generate a random color
def random_color():
    return (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))

# Draw filled circles from largest to smallest
for radius in range(190, 0, -10):
    t.penup()
    t.goto(0, -radius)
    t.pendown()
    t.fillcolor(random_color())
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

t.hideturtle()
turtle.done()
