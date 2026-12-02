import turtle
import random

# WHAT YOU'LL LEARN:
# Functions, variables, random numbers, keyboard events, and if statements.
# Complexity: Level 3 - Challenge (the game reacts to keys and checks for a catch).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 17 (45-60 minutes)
# Goal: Students combine keyboard input, coordinates, if, and a score variable.
# Teach: Trace a key press through movement to the distance check and score update.
# Practice: Students catch stars and change movement steps or the catch distance.
# Check: Ask what must be true for the score to increase.

screen = turtle.Screen()
player = None
star = None
score_writer = None
score = 0
MOVE_STEPS = 20

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# ==========================================
def create_world(background_color):
    """Set the window size and choose its background color."""
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)
    screen.title("Catch the Star")


def create_player():
    """Make and return the blue turtle that the player moves."""
    catcher = turtle.Turtle()
    catcher.shape("turtle")
    if hasattr(catcher, "shapesize"):
        catcher.shapesize(2, 2)
    catcher.color("deepskyblue")
    catcher.penup()
    catcher.goto(0, -220)
    return catcher


def create_star_marker():
    """Make a hidden turtle that writes and moves the star symbol."""
    marker = turtle.Turtle()
    marker.hideturtle()
    marker.penup()
    marker.color("gold")
    return marker


def create_score_writer():
    """Make a hidden turtle that displays the player's score."""
    writer = turtle.Turtle()
    writer.hideturtle()
    writer.penup()
    writer.color("white")
    return writer


def place_star():
    """Choose a random screen position and draw the star there."""
    star.clear()
    star_x = random.randint(-350, 350)
    star_y = random.randint(-200, 200)
    star.goto(star_x, star_y)
    star.write("*", align="center", font=("Arial", 32, "bold"))


def show_score():
    """Erase the old score and write the updated score."""
    score_writer.clear()
    score_writer.goto(-350, 250)
    score_writer.write(f"Stars caught: {score}", font=("Arial", 16, "normal"))


def check_for_star():
    """Add one point and move the star if the player reaches it."""
    global score

    if player.distance(star) < 30:
        score = score + 1
        show_score()
        place_star()


def move_player(x_change, y_change):
    """Move the player by x_change and y_change, then check for a catch."""
    new_x = player.xcor() + x_change
    new_y = player.ycor() + y_change
    player.goto(new_x, new_y)
    check_for_star()


def move_up():
    """Move the player up by MOVE_STEPS."""
    move_player(0, MOVE_STEPS)


def move_down():
    """Move the player down by MOVE_STEPS."""
    move_player(0, -MOVE_STEPS)


def move_left():
    """Move the player left by MOVE_STEPS."""
    move_player(-MOVE_STEPS, 0)


def move_right():
    """Move the player right by MOVE_STEPS."""
    move_player(MOVE_STEPS, 0)


def connect_keys():
    """Connect the arrow keys to the four player movement blocks."""
    screen.listen()
    screen.onkey(move_up, "Up")
    screen.onkey(move_down, "Down")
    screen.onkey(move_left, "Left")
    screen.onkey(move_right, "Right")


def finish_game():
    """Keep the game open so it can listen for arrow-key presses."""
    screen.mainloop()


# ==========================================
# STUDENT PLAYGROUND
# Change the choices and combine the blocks to customize the game.
# ==========================================
create_world("midnightblue")
player = create_player()
star = create_star_marker()
score_writer = create_score_writer()
place_star()
show_score()
connect_keys()

print("Use the arrow keys to catch the star!")

# TRY IT:
# Change MOVE_STEPS to make the player move farther each time.
# Change the background or player color in the toolbox.

finish_game()
