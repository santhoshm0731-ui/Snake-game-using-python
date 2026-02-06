from turtle import Turtle,Screen

class Snake:
    def __init__(self):
        self.snakes=[]
        self.create()
        self.head = self.snakes[0]
        self.head.setheading(0)
        self.head.color("blue")

    def create(self):
         x=0
         for i in range(4):
             tim= Turtle(shape='square')
             tim.color("white")
             tim.penup()
             tim.goto(x, 0)
             x -= 10
             self.snakes.append(tim)

    def move(self):
        for snake in range(len(self.snakes) - 1, 0, -1):
            new_x = self.snakes[snake - 1].xcor()
            new_y = self.snakes[snake - 1].ycor()
            self.snakes[snake].goto(new_x, new_y)
        self.head.forward(20)

    def extend(self):
        position = self.snakes[-1].position()
        tim = Turtle(shape='square')
        tim.penup()
        tim.color('white')
        tim.goto(position)
        self.snakes.append(tim)

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)


