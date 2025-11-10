from turtle import Turtle
import random

COLORS = ["red", "orange", "brown", "green", "blue", "purple"]
start_x = -320
start_y = 140
length = [2, 2.2, 2.5, 2.8, 3]

class Bricks():

    def __init__(self):
        self.brick_list = []
        self.add_brick()

    def create_brick(self):
        global start_x
        brick = Turtle()
        brick.shape("square")
        brick.color(random.choice(COLORS))
        brick_length = random.choice(length)
        brick.shapesize(stretch_len=brick_length, stretch_wid=0.8)
        brick.penup()
        brick.goto(start_x, start_y)
        self.brick_list.append(brick)
        start_x += ((brick_length * 20) + 10)

    def add_brick(self):
        global start_x,start_y
        while start_y > 40:
            while start_x <= 350:
                self.create_brick()
            start_y -= 20
            start_x = -320









