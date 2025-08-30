import turtle
import random

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

colors = ["red", "blue", "green", "yellow", "purple", "white"]
for i in range(36):
    t.color(random.choice(colors))
    t.circle(100)
    t.left(10)

turtle.done()