# Smiley Face with Turtle

import turtle
t = turtle.Turtle()

t.pensize(2)
t.pencolor("black")
t.fillcolor("yellow")

# Draw face and fill it
t.penup()
t.goto(0, -100)
t.pendown()
t.begin_fill()
t.circle(100)      # face
t.end_fill()

# Left eye (filled with white)
t.penup()
t.goto(-35, 35)
t.pendown()
t.fillcolor("black")
t.begin_fill()
t.circle(10)
t.end_fill()

# Right eye (filled with white)
t.penup()
t.goto(35, 35)
t.pendown()
t.begin_fill()
t.circle(10)
t.end_fill()

# Smile
t.penup()
t.goto(-48, -20)
t.setheading(-60)
t.pendown()
t.circle(50, 120)

turtle.done()
