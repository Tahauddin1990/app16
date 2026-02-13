
import turtle
from math import radians , cos


def draw_square(lenght: int) -> None:
    for i in range(4):
        turtle.forward(lenght)
        turtle.right(90)

def draw_circle(length: int) -> None:
    draw_square(length)
    angle = radians(45)
    radius = length * cos(angle)
    turtle.right(135)
    turtle.circle(radius)

turtle.speed('fastest')
for i in range(72):
    draw_circle(120)
    turtle.left(5)
turtle.done()