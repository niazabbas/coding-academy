import turtle
import random

# WHAT YOU'LL LEARN:
# Functions, variables, random numbers, for loops, if statements, and break.
# Complexity: Level 2 - Builder (uses a loop to run a race and check for a winner).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 10 (45-60 minutes)
# Goal: Students use random moves and a condition to decide when the race ends.
# Teach: Trace one for-loop round; explain if, return values, and break.
# Practice: Students change the random step range and observe the winner.
# Check: Ask what condition makes the loop stop early.

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# Students ignore this section at first
# ==========================================
screen = turtle.Screen()

def create_world(background_color):
    """Set the window size and background color for the race."""
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)

def draw_finish_line():
    """Draw a white finish line on the right side of the track."""
    referee = turtle.Turtle()
    referee.speed(0)
    referee.penup()
    referee.goto(300, 200) # Go to top right
    referee.pendown()
    referee.pensize(10)
    referee.right(90)
    referee.forward(400) # Draw down
    referee.hideturtle()

def create_racer(racer_color, start_y):
    """Make a turtle in racer_color and place it at height start_y.

    Return the turtle so the student section can move it later.
    """
    t = turtle.Turtle()
    t.shape("turtle")
    t.color(racer_color)
    if hasattr(t, "shapesize"):
        t.shapesize(2) # Make them big and easy to see!
    t.penup()
    t.goto(-350, start_y)
    t.pendown()
    return t

def move_forward(racer, distance):
    """Move racer forward by distance steps."""
    racer.forward(distance)

def get_random_step():
    """Choose and return a random move between 1 and 15 steps."""
    return random.randint(1, 15)

def finish_drawing():
    """Keep the window open until the player clicks it."""
    screen.exitonclick()

def is_race_on(racer):
    """Check whether racer is still running; announce it if it has won."""
    xcor = racer.xcor()
    if xcor > 280:
        winning_color = racer.pencolor()
        print(f"The {winning_color} turtle won the race!")
        return False
    return True
        

# ==========================================
# STUDENT PLAYGROUND
# Combine your blocks here!
# ==========================================

# 1. Setup the track and finish line
create_world("sandybrown")
draw_finish_line()

# 2. Create our racers (color, starting height)
# We save them in variables so we know who is who!
turtle_1 = create_racer("red", 100)
turtle_2 = create_racer("blue", 0)
turtle_3 = create_racer("green", -100)

# 3. THE RACE LOOP
# Move them all forward in small random steps, 100 times!
race_cancelled = False
try:
    for i in range(100):
        # Give each turtle a random step forward
        move_forward(turtle_1, get_random_step())
        # Check if a turtle has crossed the finish line (x = 280)
        if not is_race_on(turtle_1):
            break
      
        move_forward(turtle_2, get_random_step())
        if not is_race_on(turtle_2):
            break

        move_forward(turtle_3, get_random_step())
        if not is_race_on(turtle_3):
            break
except Exception as error:
    if error.__class__.__name__ not in ("Terminator", "TclError"):
        raise
    race_cancelled = True

# 4. Keep window open
if not race_cancelled:
    finish_drawing()

# GAME IDEAS:
# Change the background color or racer colors.
# Change get_random_step() to make the race slower or faster.
# Change the starting heights to move the racers into different lanes.