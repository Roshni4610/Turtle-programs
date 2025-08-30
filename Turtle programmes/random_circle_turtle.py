#Random Circle Using Turtle

import turtle
import random

t = turtle.Turtle()
t.speed(0)
for _ in range(30):
    t.penup()
    t.goto(random.randint(-200, 200),random.randint(-200, 200))
    t.pendown()
    t.circle(random.randint(10, 100))

turtle.done()
