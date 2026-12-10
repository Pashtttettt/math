import turtle
import math

sin_a = 0.5

cos_a = math.sqrt(1 - sin_a ** 2)

t = turtle.Turtle()
t.speed(5)

x = cos_a * 250
y = sin_a * 250
t.goto(x, 0)
t.goto(x, y)
t.goto(0, 0)

t.penup()
t.goto(x + 10, y / 2)

turtle.done()