from turtle import Turtle
import random


class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color('red')
        self.penup()
        self.location()

    def location(self):
        self.goto(random.randint(-330, 330), random.randint(-330, 330))

