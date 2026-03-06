from turtle import *
import random
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("#88A0A5")
        self.penup()
        self.shapesize(1,1)
        self.goto(0,-200)
        self.listt = [-30,-20,-40,20,30,40]
        self.setheading(int(random.choice(self.listt)))
        print("Ball created")
    def move(self):
        self.forward(2)
    def collide(self):
        self.setheading(180 - self.heading())
    def y_collide(self):
        self.setheading(-self.heading())