# Color changing Spiral

import turtle
import random

t = turtle.Turtle()
t.speed(20)
colors = ["red","blue", "green", "yellow", "purple", "orange"]

for i in range(1000):
    t.color(random.choice(colors))
    t.forward(i * 2)
    t.right(91)

turtle.done()