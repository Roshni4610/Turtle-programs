# Rotating Squares with Turtle

import turtle
t = turtle.Turtle()
t.speed(20)
for i in range(72):
    for _ in range(4):
        t.forward(100)
        t.right(90)
    t.right(5)

turtle.done()