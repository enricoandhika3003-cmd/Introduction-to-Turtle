import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("Square")

pen = turtle.Turtle()
pen.color("black")
pen.pensize(5)

for i in range(4):
    pen.forward(100)
    pen.right(90)

turtle.done()