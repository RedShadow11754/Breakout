from turtle import *
from bricks import Bricks
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
import time


screen = Screen()


chance = 0
screen.tracer(0)
screen.setup(1.0,1.0)
screen.bgcolor("#ECFAE3")

score = ScoreBoard()
ball = Ball()
# paddle = Paddle(0)
paddles = []
for i in range(11):
    paddle = Paddle(12 - (7*i))
    paddles.append(paddle)
xbricks = []

def move_right():
    # screen.tracer(0)
    for p in paddles:
        p.go_right()
    # screen.update()

def move_left():
    # screen.tracer(0)
    for p in paddles:
        p.go_left()

def create_x_bricks():
    h = -610
    for i in range(15):
        b = Bricks(h)
        xbricks.append(b)
        h += 85
create_x_bricks()
#
def create_y_bricks():
    h = -610
    for i in range(15):
        b = Bricks(h, yplace=-21)
        xbricks.append(b)
        h += 85
create_y_bricks()

def create_z_bricks():
    h = -610
    for i in range(15):
        b = Bricks(h, yplace=18)
        xbricks.append(b)
        h += 85
create_z_bricks()

screen.update()
screen.listen()
screen.onkey(move_right,"Right")
screen.onkey(move_left,"Left")

mouse_down = False
def start_drag(event):
    global mouse_down
    mouse_down = True

def stop_drag(event):
    global mouse_down
    mouse_down = False

def follow_mouse(event):
    if mouse_down:
        width = screen.window_width() / 2
        x = event.x - width
        x = max(-width + 100, min(width - 100, x))

        center_index = len(paddles) // 2
        for i, p in enumerate(paddles):
            p.setx(x + (i - center_index) * 21)

canvas = screen.getcanvas()
canvas.bind("<ButtonPress-1>", start_drag)
canvas.bind("<ButtonRelease-1>", stop_drag)
canvas.bind("<Motion>", follow_mouse)
start = time.time()
is_game_on = True
score.Highscore()
while is_game_on:
    screen.update()
    ball.move()
    if ball.xcor() > 639 or ball.xcor() < -639:
        ball.collide()
    if ball.ycor() > 349 :
        ball.y_collide()
    if ball.ycor() < -300:
        ball.hideturtle()
        del ball
        ball = Ball()
        chance +=1
    for p in paddles:
        if ball.distance(p) < 15:
            ball.y_collide()
            ball.forward(5)
    for brick in xbricks:
        if ball.distance(brick) < 40:
            brick.hideturtle()
            brick.goto(2000, 2000)
            ball.y_collide()
            ball.forward(5)
            xbricks.remove(brick)
            if len(xbricks) == 0:
                end = time.time()
                time_taken = end - start
                score.update_score(tim=f"{round(time_taken,2)}")
                brick.hideturtle()
                is_game_on = False
    if chance == 5:
        score.lose()
        break

screen.mainloop()
