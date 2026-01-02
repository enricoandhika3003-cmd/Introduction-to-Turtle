import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("Star")

pen = turtle.Turtle()
pen.color("black")
pen.pensize(5)

for i in range(5):
    pen.right(144)
    pen.forward(100)

turtle.done()