# Random Dot Grid(Turtle)

import turtle
import random

t = turtle.Turtle()
t.speed()
t.penup()

for y in range(-100, 100, 20):
    for x in range(-100, 100, 20):
        t.goto(x, y)
        t.dot(10, (random.random(), random.random(), random.random()))

turtle.done()