RIGHT = 0
DOWN = 180

from turtle import Turtle


class Paddle(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_len=8, stretch_wid=1)
        self.color("white")
        self.penup()

    def right(self):
        current_ycor = self.ycor()
        current_xcor = self.xcor()
        if current_xcor+40 > 300:
            pass
        else:
            self.goto(current_xcor + 40 , current_ycor)


    def left(self):
        current_ycor = self.ycor()
        current_xcor = self.xcor()
        if current_xcor-40 < -300:
            pass
        else:
            self.goto(current_xcor - 40, current_ycor)








