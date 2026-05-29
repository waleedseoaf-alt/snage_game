from turtle import Screen
from snake import Snake
import time
from food import Food
from score import Score

window = Screen()

window.setup(width=700, height=700)
window.bgcolor('black')
window.listen()
window.tracer(0)
snake = Snake()
food = Food()
score = Score()
game = True
while game:
    snake.move()
    window.update()
    time.sleep(0.30)
    window.listen()
    window.onkey(snake.up, 'Up')
    window.onkey(snake.down, 'down')
    window.onkey(snake.right, 'right')
    window.onkey(snake.left, 'left')

    if snake.head.distance(food) < 15:
        food.location()
        snake.new_segment()
        score.update_score()

    if snake.head.xcor() > 330 or snake.head.xcor() < -330 or snake.head.ycor() < -330 or snake.head.ycor() > 330:
        score.game_over()
        window.update()
        game = False

    for j in snake.squares[:-1]:
        if snake.head.distance(j) < 5:
            score.game_over()
            window.update()
            game = False

window.exitonclick()
