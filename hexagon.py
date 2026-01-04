import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Hexagon")

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

colors = ["brown1", "chocolate1", "gold1", "chartreuse2", "darkslategray3", "orchid2"]

for i in range(6):
    pen.color(colors[i%6])
    pen.forward(100)
    pen.right(60)

turtle.done()