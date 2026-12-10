import turtle
import math

t = turtle.Turtle()
t.speed(0)

t.penup()

for x in range(-360, 361):
    a = math.radians(x)
    y = math.sqrt(1 - math.cos(a)**2)

    if math.sin(a) < 0:
        y = -y

    t.goto(x, y * 100)

    if x == -360:
        t.pendown()

turtle.done()