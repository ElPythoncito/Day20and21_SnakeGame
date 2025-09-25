from turtle import Turtle

logo = r"""
    ╔══════════════════════════╗
    ║ 🎮🎮🎮 EL PYTHONCITO XD 🐍🐍🐍🐍  ║
    ╚══════════════════════════╝               
"""


class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.scoreSnake = 0
        self.color("white")
        self.penup()
        self.penup()
        self.teleport(-280, 240)
        self.hideturtle()
        self.update()

    def update(self):
        self.write(f"Score 🏆: {self.scoreSnake}", font=("Times new roman", 20, "normal"))

    def game_over(self):
        self.teleport(-200, 0)
        self.write(f"GAME OVER 😎!!!", font=("Times new roman", 40, "normal"))

    def increase(self):
        self.scoreSnake += 1
        self.clear()
        self.update()
