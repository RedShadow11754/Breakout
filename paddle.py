from turtle import *
class Paddle(Turtle):
    def __init__(self,i):
        super().__init__()
        self.i = i
        self.create_paddle()
    def create_paddle(self):
        self.shape("square")
        self.color("#2B2828")
        self.penup()
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.goto(12-(3 * self.i),-250)
        print("Paddle created")
    def go_right(self):
        add = self.xcor()
        self.goto(add + 80,-250)
    def go_left(self):
        add = self.xcor()
        self.goto(add-80,-250)