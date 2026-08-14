import turtle
import time
import random

delay = 0.1
score = 0
high_score = 0
game_over = False

# setup screen

wn = turtle.Screen()
wn.title("Snake Game by @chirag_g210")
wn.bgcolor("#0F172A")
wn.setup(width=600, height=600)
wn.tracer(0)  # turn off the screen updates


# snake head

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#39FF14")
head.penup()
head.goto(0, 0)
head.direction = "stop"


# snake food

food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("#FF4444")
food.penup()
food.goto(0, 100)


# snake segments

segments = []


# score display

pen = turtle.Turtle()
pen.speed(0)
pen.color("#F8FAFC")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0",
          align="center",
          font=("Arial", 18, "bold"))


# game over display

message = turtle.Turtle()
message.speed(0)
message.color("#F8FAFC")
message.penup()
message.hideturtle()


# functions

def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def stop():
    head.direction = "stop"


def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)


def update_score():
    pen.clear()
    pen.write("Score: {}  High Score: {}".format(score, high_score),
              align="center",
              font=("Arial", 18, "bold"))


def reset_game():
    global score
    global delay
    global game_over

    # remove all snake body segments

    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()

    # reset snake

    head.goto(0, 0)
    head.direction = "stop"

    # reset food

    food.goto(0, 100)

    # reset score

    score = 0
    delay = 0.1
    game_over = False

    message.clear()
    update_score()


def restart_game():
    if game_over:
        reset_game()


def end_game():
    global game_over

    game_over = True
    head.direction = "stop"

    message.goto(0, 20)
    message.write("GAME OVER",
                  align="center",
                  font=("Arial", 28, "bold"))

    message.goto(0, -20)
    message.write("Press R to Restart",
                  align="center",
                  font=("Arial", 16, "normal"))


# keyboard bindings

wn.listen()

wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

wn.onkeypress(stop, "space")
wn.onkeypress(restart_game, "r")


# main game loop

while True:

    wn.update()

    if not game_over:

        # wall collision

        if head.xcor() > 290 or head.xcor() < -290:
            end_game()

        if head.ycor() > 240 or head.ycor() < -290:
            end_game()


        # collision with the food

        if head.distance(food) < 20:

            # move food to random spot

            x = random.randint(-280, 280)
            y = random.randint(-280, 220)

            food.goto(x, y)


            # add new segment

            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color("#006D3C")
            new_segment.penup()

            segments.append(new_segment)


            # increase score

            score += 10

            if score > high_score:
                high_score = score

            update_score()

            # increase speed

            if delay > 0.05:
                delay -= 0.002


        # move snake body

        for index in range(len(segments) - 1, 0, -1):

            x = segments[index - 1].xcor()
            y = segments[index - 1].ycor()

            segments[index].goto(x, y)


        # move first segment with head

        if len(segments) > 0:

            x = head.xcor()
            y = head.ycor()

            segments[0].goto(x, y)


        # move head

        move()


        # self collision

        for segment in segments:

            if segment.distance(head) < 20:
                end_game()
                break


    time.sleep(delay)