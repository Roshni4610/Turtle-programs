# Gradient Squares with Turtle

import turtle
t = turtle.Turtle()
t.speed(0)
colors = ["#ff9999", "#ff6666", "#ff3333", "#ff0000", "#cc0000"]

for i in range(360):
    t.color(colors[i % len(colors)])
    t.begin_fill()
    for _ in range(4):
        t.forward(100 - i * 0.5)
        t.right(90)
    t.end_fill()
    t.penup()
    t.forward(5)
    t.right(5)
    t.pendown()

turtle.done()