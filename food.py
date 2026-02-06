from  turtle import Turtle
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("red")
        self.shapesize(0.5)
        self.speed("fastest")
        self.penup()
        self.refresh()


    def refresh(self):
        x_p = random.randint(-280, 280)
        y_p = random.randint(-230, 230)
        self.goto(x_p,y_p)

    def position(self):
        return super().position()





