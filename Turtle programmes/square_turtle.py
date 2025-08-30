#Draw a square using turtle

import turtle

t = turtle.Turtle()
t.speed(3)
t.pencolor("blue")
t.fillcolor("yellow")
t.begin_fill()

for _ in range(4):
    t.forward(100)
    t.left(90)

t.end_fill()
turtle.done()
