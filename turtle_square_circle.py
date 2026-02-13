import turtle
import math


def draw_square(lenght: int) -> None:
    for i in range(4):
        turtle.forward(lenght)
        turtle.right(90)

def draw_circle(length: int) -> None:
    draw_square(length)
    angle = math.radians(45)
    radius = length * math.cos(angle)
    turtle.right(135)
    turtle.circle(radius)

draw_circle(300)
turtle.done()