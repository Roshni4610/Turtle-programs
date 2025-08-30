# Snowflake pattern

import turtle

t = turtle.Turtle()
t.speed(0)

def branch(length):
    # Save staring heading
    start_heading = t.heading()

    for _ in range(3):
        t.forward(length)
        t.backward(length)
        t.right(45)

    t.left(90)

    for _ in range(3):
        t.forward(length)
        t.backward(length)
        t.left(45)

    # Restore starting heading
    t.setheading(start_heading)

# Draw 8 branches around the center
for _ in range(8):
    branch(60)
    t.right(45)

turtle.done()