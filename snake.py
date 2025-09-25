from turtle import Turtle, Screen

POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90.0
LEFT = 180.0
DOWN = 270.0
RIGHT = 0.0


class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.headSnake = self.segments[0]

    def create_snake(self):
        for position in POSITIONS:
            self.add_segment(position)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())

    def move(self):
        for segment in range(len(self.segments) - 1, 0, -1):
            x = self.segments[segment - 1].xcor()
            y = self.segments[segment - 1].ycor()
            self.segments[segment].goto(x, y)

        self.headSnake.forward(MOVE_DISTANCE)

    def up(self):
        if self.headSnake.heading() != DOWN:
            self.headSnake.setheading(UP)

    def left(self):
        if self.headSnake.heading() != RIGHT:
            self.headSnake.setheading(LEFT)

    def right(self):
        if self.headSnake.heading() != LEFT:
            self.headSnake.setheading(RIGHT)

    def down(self):
        if self.headSnake.heading() != UP:
            self.headSnake.setheading(DOWN)
