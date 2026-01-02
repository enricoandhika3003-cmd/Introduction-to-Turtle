import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("Spiral")

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

colors = ["red", "orange", "yellow", "green", "blue", "violet", "indigo"]

distance = 5
for i in range(100):
    pen.color(colors[i%7])
    pen.forward(distance)
    pen.right(30)
    distance += 3

turtle.done()