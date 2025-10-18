from turtle import Turtle

STARTING_POSITON = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
RIGHT_ANGLE = 0
UP_ANGLE = 90
LEFT_ANGLE = 180
DOWN_ANGLE = 270

class Snake:
    def __init__(self):
        self.body_segments = []
        self.create_snake()
        self.head=self.body_segments[0]


    def create_snake(self):
        for position in STARTING_POSITON:
            self.add_segment(position)


    def add_segment(self,position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.body_segments.append(new_segment)

    def move(self):
        for seg_num in range(len(self.body_segments) - 1, 0, -1):
            new_x = self.body_segments[seg_num - 1].xcor()
            new_y = self.body_segments[seg_num - 1].ycor()
            self.body_segments[seg_num].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)


    def up(self):
        if self.head.heading() != DOWN_ANGLE:
            self.head.setheading(UP_ANGLE)

    def down(self):
        if self.head.heading() != UP_ANGLE:
            self.head.setheading(DOWN_ANGLE)


    def left(self):
        if self.head.heading() != RIGHT_ANGLE:
            self.head.setheading(LEFT_ANGLE)

    def right(self):
        if self.head.heading() != LEFT_ANGLE:
            self.head.setheading(RIGHT_ANGLE)

    def grow(self):
        self.add_segment(self.body_segments[-1].position())
