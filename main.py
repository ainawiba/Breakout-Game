from turtle import Screen,Turtle
import time
from brick import Bricks
from paddle import Paddle
from ball import Ball
from score import Scoreboard


screen = Screen()
screen.setup(width=700,height=500)
screen.bgcolor("black")
screen.title("Breakout Game")

brick = Bricks()
paddle = Paddle()
paddle.goto(0,-220)
ball = Ball()
score = Scoreboard()
screen.listen()
screen.onkey(paddle.right, "Right")
screen.onkey(paddle.left,"Left")


while True:
    time.sleep(ball.ball_speed)
    screen.update()
    ball.move()

    #collition with wall
    if ball.ycor() >= 240:
        ball.y_bounce()

    if ball.xcor() >= 340 or ball.xcor() <= -340:
        ball.x_bounce()

    #collition with paddle
    if ball.distance(paddle) < 30 or ball.distance(paddle.xcor()+40,paddle.ycor()) < 30 or ball.distance(paddle.xcor()-40,paddle.ycor()) < 30:
        ball.y_bounce()
        ball.ball_speed *= 0.5

    #collition with bricks
    for br in brick.brick_list:
        if ball.distance(br) < 30:
            br.hideturtle()
            score.increase_score()
            brick.brick_list.remove(br)

    #game over
    if ball.ycor() < -280 or len(brick.brick_list) == 0:
        score.game_over()
        break

screen.exitonclick()