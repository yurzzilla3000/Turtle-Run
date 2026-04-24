from turtle import *
from random import randint
number = 15
screen = Screen()
screen.setup(width = 1.0, height = 1.0)
startx = -860
endx = 860
speed(0)
penup()
goto(startx, 540)
pendown()
goto(startx, -540)
penup()
goto(endx, 540)
pendown()
goto(endx, -540)
colors = ["red", "blue", "green", "black", "grey", "orange", "yellow", "crimson", "pink", "cyan"]
turtles = []
for i in range(number):
    turtles.append(Turtle)
    turtles[i] = Turtle("turtle")
    turtles[i].speed(8)
    color = colors[randint(0,len(colors)-1)]
    turtles[i].color(color)
    turtles[i].penup()
    turtles[i].goto(startx, -420+i*(960//number))
    turtles[i].pendown()




game = True



def move(t):
    global game
    if randint(0,100) == 4:
        if randint(0,5) == 5:
            if randint(0,10) == 6:
                t.forward(1000)
            else:

                t.forward(500)
        else:
            t.forward(300)
    else:
        t.forward(randint(1,30))
    if t.xcor()>= 860:
        game = False
    

while game:
    for i in turtles:
        move(i)
    

exitonclick()