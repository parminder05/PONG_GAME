from turtle import Turtle
import time
class Pong_Ball(Turtle):
	def __init__(self):
		super().__init__()
		self.shape("circle")
		self.color("black")
		self.x_move=10
		self.y_move=10
		self.increase_speed=0.1

	def ball_move(self):
		self.penup()
		new_x=self.xcor()+self.x_move
		new_y=self.ycor()+self.y_move
		self.goto(new_x,new_y)

	def wall_bounce(self):
		self.y_move *= -1

	def paddle_bounce(self):
		self.x_move*=-1
		self.increase_speed*=0.9

	def reset_position(self):
		self.goto(0,0)
		self.x_move*=-1
		self.increase_speed=0.1
