from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

 
game_is_on = True
snake = Snake()
food = Food()
score = Scoreboard()


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake game")
screen.tracer(0)

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect collision 
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        score.increase_scoreboard()
    # Detect collison with wall
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        score.reset()
        snake.reset()

    # Detect collision with tail
    for segment in snake.segments[1:]:
         
        if snake.head.distance(segment) < 10:
            score.reset()
            snake.reset()
    # If head collides with any segment of tail:
        #Trigger game_over

screen.exitonclick()
