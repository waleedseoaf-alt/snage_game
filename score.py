from turtle import Turtle


class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.penup()
        self.goto(0, 310)
        self.hideturtle()
        self.score = 0
        self.write_score()

    def write_score(self):
        self.clear()
        self.write(self.score, align='center', font=('arial', 20, 'bold'))

    def update_score(self):
        self.score += 1
        self.write_score()

    def game_over(self):
        self.color('white')
        self.goto(0, 0)
        self.write('game over', align='center', font=('arial', 30, 'bold'))



