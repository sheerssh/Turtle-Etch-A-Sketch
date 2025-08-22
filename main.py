from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

tim.color("red")
tim.shape("turtle")
screen.listen()

def move_forward():
    tim.forward(10)

def move_backwards():
    tim.backward(10)

def counter_clockwise():
    tim.left(20)

def clockwise() :
    tim.right(20)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

screen.onkey(key="w", fun= move_forward)
screen.onkey(key="s", fun= move_backwards)
screen.onkey(key="a", fun= counter_clockwise)
screen.onkey(key="d", fun= clockwise)
screen.onkey(key="c", fun= clear)

screen.exitonclick()