import turtle
import random

# WHAT YOU'LL LEARN:
# Functions, variables, lists, random choices, and mouse-click events.
# Complexity: Level 3 - Challenge (the program reacts to clicks and makes random choices).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 16 (45-60 minutes)
# Goal: Students combine mouse clicks, functions, lists, and random choices.
# Teach: Trace a click into place_stamp and follow the color/size/turn blocks.
# Practice: Students make a color theme and test how each random choice changes a stamp.
# Check: Ask which function runs after a click and what it chooses randomly.

screen = turtle.Screen()
t = None
stamp_colors = []

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# ==========================================
def create_world():
    """Set the window size, title, and white background."""
    screen.setup(width=1400, height=1200)
    screen.title("Turtle Stamp Masterpiece")
    screen.bgcolor("white")

def create_character():
    """Make and return a turtle that can leave stamps without drawing lines."""
    stamp_turtle = turtle.Turtle()
    stamp_turtle.shape("turtle")
    stamp_turtle.speed(0)
    stamp_turtle.penup()
    return stamp_turtle

def get_random_color():
    """Choose and return one color at random from stamp_colors."""
    return random.choice(stamp_colors)

def get_random_size():
    """Choose and return a random size from 1 to 8."""
    return random.randint(1, 8)

def get_random_turn():
    """Choose and return a random direction in degrees."""
    return random.randint(0, 360)

def place_stamp(x, y):
    """Leave a colorful, turned turtle stamp where the screen was clicked.

    x and y are the click's screen coordinates. Size changes only on Turtle
    versions that support turtlesize.
    """
    t.goto(x, y)
    t.color(get_random_color())

    if hasattr(t, "turtlesize"):
        stamp_size = get_random_size()
        t.turtlesize(stamp_size, stamp_size, 2)

    t.setheading(get_random_turn())
    t.stamp()

def listen_for_clicks():
    """Connect screen clicks to the place_stamp block."""
    screen.onclick(place_stamp)

def finish_drawing():
    """Keep the screen open so it can listen for clicks."""
    screen.mainloop()


# ==========================================
# STUDENT PLAYGROUND
# Choose your stamp colors, then use the click-to-stamp blocks.
# ==========================================
create_world()
t = create_character()
stamp_colors = ["mediumpurple", "dodgerblue", "hotpink", "gold", "limegreen", "tomato"]
listen_for_clicks()

print("Click anywhere on the screen to leave a stamp!")
finish_drawing()

# GAME IDEAS:
# Change the colors in stamp_colors to make a new theme.
# Change the random size range or turn range in the toolbox.