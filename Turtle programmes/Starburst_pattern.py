# Starburst Pattern with turtle

import turtle

t = turtle.Turtle()
t.speed(0)

for i in range(36):
    t.forward(100)
    t.right(120)
    t.forward(100)
    t.left(60)
    t.forward(100)
    t.right(120)
    t.forward(100)
    t.left(10)

turtle.done()