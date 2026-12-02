import turtle

# WHAT YOU'LL LEARN:
# Functions, lists, variables, for loops, list positions, and the remainder (%) operator.
# Complexity: Level 2 - Builder (uses a repeating loop and a color list).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 12 (45-60 minutes)
# Goal: Students use list positions and % to cycle through colors.
# Teach: Trace step % len(colors) and see how it returns a repeating list position.
# Practice: Students change the color list, loop count, and turn angle.
# Check: Ask why the color pattern starts over when the loop has more steps than colors.

screen = turtle.Screen()
t = turtle.Turtle()

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# ==========================================
def create_world(background_color):
    """Set the drawing window size and background color."""
    screen.setup(width=900, height=900)
    screen.bgcolor(background_color)

def create_character():
    """Set the turtle's drawing speed and pen width."""
    t.speed(0)
    t.width(2)

def choose_pen_color(color):
    """Choose the color the turtle will use for its next line."""
    t.pencolor(color)

def move_forward(distance):
    """Move the turtle forward by distance steps."""
    t.forward(distance)

def turn_left(angle):
    """Turn the turtle left by angle degrees."""
    t.left(angle)

def finish_drawing():
    """Keep the window open until the player clicks it."""
    screen.exitonclick()


# ==========================================
# STUDENT PLAYGROUND
# Combine your blocks here!
# ==========================================
create_world("black")
create_character()

colors = ["red", "purple", "blue", "green", "orange", "yellow"]

# Repeat 250 times to draw a colorful spiral. Try changing 250 or 3.
# The remainder (%) cycles back to the first color when the list ends.
for step in range(250):
    choose_pen_color(colors[step % len(colors)])
    move_forward(step * 3)
    turn_left(91)

finish_drawing()

# GAME IDEAS:
# Change the colors list, repeat count, movement multiplier, or turning angle.
# Try a different turn angle to make a new pattern.