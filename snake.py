from turtle import Turtle
class Snake:
  def __init__(self):
    self.position=[-20, 0, 20, 40, 60]
    self.squares=[]
    self.create_snake()
    self.head= self.squares[-1]
  def create_snake(self):
    for j in range(len(self.position)):
      segment= Turtle()
      segment.shape('square')
      segment.color('white')
      segment.penup()
      segment.goto(self.position[j], 0)
      self.squares.append(segment)
  def new_segment(self):
    new_segment= Turtle()
    new_segment.shape('square')
    new_segment.color('white')
    new_segment.penup()
    new_segment.goto(self.squares[0].pos)
    self.squares.insert(0, new_segment)
  def move(self):
    for j in range(len(self.squares)-1):
      self.squares[j].goto(self.squares[j+1].pos())
    self.head.forward(20)
  def up (self):
    self.head.setheading(90)
  def down (self):
    self.head.setheading(270)
  def right (self):
    self.head.setheading(0)
  def left (self):
    self.head.setheading(180)
  def game_over(self):
    for j in self.squares:
      if self.head.distance(j) <5:
        game= False