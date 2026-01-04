import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Rectangle")

pen = turtle.Turtle()
pen.color("white")
pen.pensize(10)

length = 200
width = length/2
for i in range(2):
    pen.forward(length)
    pen.right(90)
    pen.forward(width)
    pen.right(90)

turtle.done()