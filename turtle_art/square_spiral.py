"""Draw a square spiral with turtle graphics.

My original version was about 80 lines of repeated forward/left commands.
A loop does the same in a few lines and makes the spiral easy to change.
"""

import turtle


def square_spiral(pen, start=200, step=5, min_length=5):
    length = start
    while length >= min_length:
        pen.forward(length)
        pen.left(90)
        length -= step


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.bgcolor("black")
    pen = turtle.Turtle()
    pen.speed(0)
    pen.color("yellow")
    square_spiral(pen)
    turtle.done()
