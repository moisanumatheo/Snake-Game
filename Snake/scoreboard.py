from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.score=0
        self.penup()
        self.hideturtle()
        self.speed("fastest")
        self.goto(0, 270)

    def show_score(self):
        self.write(f"Score : {self.score}", align='center',move=False, font=('Arial', 20, 'bold'))

    def increase_score(self):
        self.score+=1
        self.clear()
        self.show_score()

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER!", align='center', font=('Arial', 20, 'bold'))