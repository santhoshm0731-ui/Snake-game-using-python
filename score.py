from  turtle import  Turtle
from tkinter import messagebox
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.scores=0
        self.highscore=0
        self.penup()
        self.color('white')
        self.hideturtle()
        self.goto(0, 220)
        self.write(arg=f'Score: {self.scores}  Highscore:{self.highscore}', align="center", font=("Arial", 10, "bold"))


    def update(self):
       if self.scores > self.highscore:
           messagebox.showinfo(title="Game over", message=f'New high score: {self.scores}')
           self.highscore = self.scores
           with open('data.txt', 'w') as new_score:
               new_score.write(str(self.highscore))
       else:
           messagebox.showinfo(title="Game over", message=f'High score: {self.highscore}')

    def increase(self):
        self.clear()
        self.write(arg=f'Score: {self.scores}  Highscore:{self.highscore}', align="center", font=("Arial", 10, "bold"))





