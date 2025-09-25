from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Score
import time

my_screen = Screen()
my_screen.setup(width=600, height=600)
my_screen.bgcolor("black")
my_screen.title("My Snake Game Pythoncito!!!")
my_screen.tracer(0)

snake = Snake()
food = Food()
score = Score()

# -------------------------------
my_screen.listen()
my_screen.onkey(key="Up", fun=snake.up)
my_screen.onkey(key="Down", fun=snake.down)
my_screen.onkey(key="Left", fun=snake.left)
my_screen.onkey(key="Right", fun=snake.right)


game_on = True
while game_on:
    my_screen.update()
    time.sleep(0.1)
    snake.move()

    # Collision with food
    if snake.headSnake.distance(food) < 15:
        food.refresh()
        snake.extend()
        score.increase()
        score.update()

    # Collision with wall
    if (snake.headSnake.xcor() > 295
            or snake.headSnake.xcor() < -295
            or snake.headSnake.ycor() > 295
            or snake.headSnake.ycor() < -295):
        game_on = False
        score.game_over()

    # Collision with tail
    for segment in snake.segments:
        if segment == snake.headSnake:
            pass
        elif snake.headSnake.distance(segment) < 10:
            game_on = False
            score.game_over()

my_screen.exitonclick()
