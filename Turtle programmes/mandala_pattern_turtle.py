# Mandala Pattern turtle

import turtle
t = turtle.Turtle()
t.speed(20)
colors = ["red", "blue", 'green', "yellow", "purple"]

for i in range(36):
    t.color(colors[i % 5])
    for _ in range(4):
        t.forward(100)
        t.right(90)
    t.right(10)

turtle.done()