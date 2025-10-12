import turtle
import time
import random

# Game settings
WIDTH, HEIGHT = 600, 600
DELAY_START = 0.12
GRID_SIZE = 20

delay = DELAY_START
score = 0
high_score = 0

# Screen setup
wn = turtle.Screen()
wn.title("Snake Game")
wn.bgcolor("green")
wn.setup(width=WIDTH, height=HEIGHT)
wn.tracer(0)

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(random.randint(- (WIDTH//2 - GRID_SIZE)//GRID_SIZE, (WIDTH//2 - GRID_SIZE)//GRID_SIZE) * GRID_SIZE,
          random.randint(- (HEIGHT//2 - GRID_SIZE)//GRID_SIZE, (HEIGHT//2 - GRID_SIZE)//GRID_SIZE) * GRID_SIZE)

# Body segments
segments = []

# Scoreboard
pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()
pen.penup()
pen.color("white")
pen.goto(0, (HEIGHT//2) - 40)
pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 18, "normal"))

# Game over pen
game_over_pen = turtle.Turtle()
game_over_pen.speed(0)
game_over_pen.hideturtle()
game_over_pen.penup()
game_over_pen.color("white")


# Movement functions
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


def move():
    x = head.xcor()
    y = head.ycor()
    if head.direction == "up":
        head.sety(y + GRID_SIZE)
    if head.direction == "down":
        head.sety(y - GRID_SIZE)
    if head.direction == "left":
        head.setx(x - GRID_SIZE)
    if head.direction == "right":
        head.setx(x + GRID_SIZE)


def place_food_random():
    max_x = (WIDTH // 2 - GRID_SIZE) // GRID_SIZE
    max_y = (HEIGHT // 2 - GRID_SIZE) // GRID_SIZE
    x = random.randint(-max_x, max_x) * GRID_SIZE
    y = random.randint(-max_y, max_y) * GRID_SIZE
    food.goto(x, y)


def update_scoreboard():
    pen.clear()
    pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 18, "normal"))


def reset_game():
    """Show GAME OVER, clear body, reset head and scores (keeps high score)."""
    global score, delay, segments
    # Show GAME OVER
    game_over_pen.goto(0, 0)
    game_over_pen.write("GAME OVER", align="center", font=("Courier", 36, "bold"))
    wn.update()
    time.sleep(1.5)
    game_over_pen.clear()

    # Reset head
    head.goto(0, 0)
    head.direction = "stop"

    # Hide segments off-screen and clear list
    for seg in segments:
        seg.goto(1000, 1000)
    segments = []

    # Reset score and delay
    score = 0
    delay = DELAY_START
    update_scoreboard()


# Keyboard bindings
wn.listen()
# Arrow keys
wn.onkey(go_up, "Up")
wn.onkey(go_down, "Down")
wn.onkey(go_left, "Left")
wn.onkey(go_right, "Right")
# WASD keys
wn.onkey(go_up, "w")
wn.onkey(go_down, "s")
wn.onkey(go_left, "a")
wn.onkey(go_right, "d")


# Main game loop
try:
    while True:
        wn.update()

        # Check collision with wall
        half_w = WIDTH // 2
        half_h = HEIGHT // 2
        if head.xcor() > half_w - GRID_SIZE or head.xcor() < -half_w + GRID_SIZE \
           or head.ycor() > half_h - GRID_SIZE or head.ycor() < -half_h + GRID_SIZE:
            # update high score before resetting
            if score > high_score:
                high_score = score
            reset_game()

        # Check collision with food
        if head.distance(food) < 15:
            place_food_random()

            # Add a new segment
            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color("grey")
            new_segment.penup()
            segments.append(new_segment)

            # Speed up slightly
            delay = max(0.03, delay - 0.003)
            score += 10
            if score > high_score:
                high_score = score
            update_scoreboard()

        # Move segments in reverse order
        for i in range(len(segments) - 1, 0, -1):
            x = segments[i - 1].xcor()
            y = segments[i - 1].ycor()
            segments[i].goto(x, y)

        # Move first segment to head
        if len(segments) > 0:
            segments[0].goto(head.xcor(), head.ycor())

        move()

        # Check collision with body
        for seg in segments:
            if seg.distance(head) < 10:
                if score > high_score:
                    high_score = score
                reset_game()
                break

        time.sleep(delay)

except turtle.Terminator:
    # This exception may be raised when closing the turtle window; just exit cleanly.
    pass
