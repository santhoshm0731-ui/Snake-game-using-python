import time
from turtle import Screen
from tkinter import messagebox
from score import Score
from snake import Snake
from food import Food

paused=False

def pause():
    global paused
    paused=True

def resume():
    global paused
    paused=False

screen=Screen()
def scrn():
    screen.title("Snake Game")
    screen.bgcolor("black")
    screen.setup(width=600, height=500)

scrn()

level = screen.textinput(title="Level: ", prompt=f'choose difficulty level (easy/hard)').lower()
if level == "easy":
      s = 0.2
else:
      s = 0.1

def restart():
    global paused,screen,s
    screen=Screen()
    scrn()
    screen.tracer(0)
    sn = Snake()
    screen.listen()
    screen.onkey(fun=sn.up,key='Up')
    screen.onkey(fun=sn.down,key='Down')
    screen.onkey(fun=sn.left,key='Left')
    screen.onkey(fun=sn.right,key='Right')
    screen.onkey(fun=pause,key="p")
    screen.onkey(fun=resume,key='r')

    sc=Score()
    try:
        with open("data.txt", 'r') as file:
            sc.highscore=int(file.read())
    except (FileNotFoundError,ValueError):
        sc.highscore=0

    sc.increase()

    fd=Food()

    game=True
    while game:
        if not paused:
            sn.move()
        if sn.head.distance(fd.position())<15:
            fd.hideturtle()
            sc.scores+=1
            fd = Food()
            sc.increase()
            sn.extend()

        if sn.head.xcor()>285 or sn.head.xcor()<-299 or sn.head.ycor()>240 or sn.head.ycor()<-239:
            game=False
            sc.update()
            sc.increase()
            break

        for dis in sn.snakes[1:]:
            if sn.head.distance(dis)<10:
                game=False
                sc.update()
                sc.increase()
                break

        screen.update()
        time.sleep(s)
    c=messagebox.askquestion(title="Restart? ",message="Do you want to restart?  ")
    if c=='yes':
        screen.clear()
        restart()

restart()
screen.exitonclick()
