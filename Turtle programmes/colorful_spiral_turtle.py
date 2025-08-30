# Colorful Spiral with Turtle

import turtle
import colorsys

t = turtle.Turtle()
t.speed(0)
hue = 0.0
for i in range(360):

    t.pencolor(col)
    t.forward(i * 3 / 5 + i)
    t.left(59)
    t.circle(i * 0.1)
    hue += 0.005
turtle.done()
