from turtle import *
import random

class Bricks(Turtle):
    def __init__(self,h = -610,height=4,yplace=-60):
        super().__init__()
        r = random.randint(1, 255)
        g = random.randint(1, 255)
        b = random.randint(1, 255)
        self.h = h
        self.penup()
        self.shape("square")
        self.shapesize(1.7,height)
        self.width(50)
        self.color((r/255,g/255,b/255))
        self.goto(self.h,yplace)
