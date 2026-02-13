import turtle


def draw_square(lenght: int) -> None:
    for i in range(4):
        turtle.forward(lenght)
        turtle.right(90)


for i in range(72):
    draw_square(120)
    turtle.left(5)
turtle.done()