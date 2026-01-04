import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("yellow")
screen.title("Equilateral")

pen = turtle.Turtle()
pen.color("black")
pen.pensize(5)

for i in range(3):
    pen.forward(200)
    pen.left(120)

pen.up()
pen.left(15)
pen.forward(105)
pen.down()

for i in range(23):
    pen.forward(1.5)
    pen.left(15)

pen.up()
pen.left(90)
pen.forward(30)
pen.down()
pen.forward(75)

turtle.done()