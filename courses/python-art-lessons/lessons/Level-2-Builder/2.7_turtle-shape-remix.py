import turtle

# WHAT YOU'LL LEARN:
# Functions with parameters, variables, lists, for loops, and changing values.
# Complexity: Level 2 - Builder (uses a list and loop to repeat drawing blocks).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 13 (45-60 minutes)
# Goal: Students combine a function, a list, a loop, and a changing variable.
# Teach: Trace how each color is used and how square_size grows after each square.
# Practice: Students remix the colors, spacing, starting size, and growth amount.
# Check: Ask why square_size has a different value on each loop repetition.

screen = turtle.Screen()
t = turtle.Turtle()

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# ==========================================
def create_world(background_color):
    """Set the window size and choose its background color."""
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)
    screen.title("Shape Remix")


def prepare_character():
    """Set the turtle's speed and pen width before drawing."""
    t.speed(0)
    t.width(3)


def draw_square(color, size):
    """Draw a square using the chosen color and side length.

    color chooses the line color. size is the length of each side.
    The for loop repeats the forward-and-turn commands four times.
    """
    t.color(color)
    for _ in range(4):
        t.forward(size)
        t.left(90)


def move_to_next_square(distance):
    """Move forward without drawing to make space for the next square."""
    t.penup()
    t.forward(distance)
    t.pendown()


def finish_drawing():
    """Keep the window open until the player clicks it."""
    screen.exitonclick()


# ==========================================
# STUDENT PLAYGROUND
# Change the list and numbers to remix the pattern.
# ==========================================
create_world("white")
prepare_character()

# The loop uses one color for each square in this list.
colors = ["red", "orange", "gold", "green", "blue", "purple"]
square_size = 40

# Start on the left side so all the squares fit on the screen.
t.penup()
t.goto(-250, -80)
t.pendown()

for color in colors:
    draw_square(color, square_size)
    move_to_next_square(60)
    square_size = square_size + 10

# TRY IT:
# Add or remove colors to change how many squares are drawn.
# Change 40 to change the first square's size.
# Change 60 to change the space between squares.
# Change + 10 to make each square grow by a different amount.

finish_drawing()
