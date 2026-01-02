import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("Spiral")

pen = turtle.Turtle()
pen.pensize(5)

for i in range(25):
    pen.color("red")
    pen.forward(5)
    pen.right(1)

for i in range(25):
    pen.color("orange")
    pen.forward(4.5)
    pen.right(2)

for i in range(25):
    pen.color("yellow")
    pen.forward(4)
    pen.right(3)

for i in range(25):
    pen.color("green")
    pen.forward(3.5)
    pen.right(4)

for i in range(25):
    pen.color("blue")
    pen.forward(3)
    pen.right(5)

for i in range(25):
    pen.color("purple")
    pen.forward(2.5)
    pen.right(6)

for i in range(25):
    pen.color("pink")
    pen.forward(2)
    pen.right(7)


turtle.done()