from turtle import Turtle, Screen
from paddle import New_Paddle
from ball import Pong_Ball
from score_board import Score
import time

screen=Screen()

screen.setup(800, 600)
screen.bgcolor("white")
screen.title("PONG GAME")
screen.tracer(0)

#for right paddle
r_paddle=New_Paddle(350, 0)

#for left paddle
l_paddle=New_Paddle(-350, 0)

count=0
score=Score()
ball=Pong_Ball()


screen.listen()
screen.onkey(r_paddle.go_up,"Up")
screen.onkey(r_paddle.go_down,"Down")

screen.onkey(l_paddle.go_up,"w")
screen.onkey(l_paddle.go_down,"s")


game_is_on=True
while game_is_on:

	time.sleep(ball.increase_speed)
	screen.update()
	ball.ball_move()

#collision with the top walls and the bottom wall

	if ball.ycor() >285 or ball.ycor() <-285:
		ball.wall_bounce()
		

#collision with the paddles
	if ball.distance(r_paddle)<50 and ball.xcor()>320 or ball.distance(l_paddle)<50 and ball.xcor()<-320:
		ball.paddle_bounce() 
		

#ball moves outside of left

	if ball.xcor()>400: 
		ball.reset_position()
		score.right_score()
		
		

#ball moves outside of right
	if ball.xcor()<-400: 
		ball.reset_position()
		score.left_score()

		

screen.exitonclick()

