from turtle import Turtle

ALIGN = "center"
FONT = ("Courier", 16, "bold")

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.setpos(250, 200)
        self.hideturtle()
        self.update_score()

    def update_score(self):
        self.write(f"Score : {self.score}", False, align=ALIGN, font=FONT)

    def increase_score(self):
        self.score += 3
        self.clear()
        self.update_score()

    def game_over(self):
        self.home()
        self.write("GAME OVER!", False, align=ALIGN, font=FONT)