import turtle
import random

# WHAT YOU'LL LEARN:
# Functions, variables, lists, random numbers, for/while loops, if, and break.
# Complexity: Level 2 - Builder (several racers take turns in loops).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 11 (45-60 minutes)
# Goal: Students use lists and nested loops to manage several racers.
# Teach: Match each color to its starting position; trace one while-loop round.
# Practice: Students add a racer and update the matching list and loop count.
# Check: Ask what the inner for loop does during each while-loop round.

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# Students can use these blocks below
# ==========================================
screen = turtle.Screen()

def create_world(background_color):
    """Set the window size, background color, and race title."""
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)
    screen.title("The Great Turtle Race!")

def draw_finish_line():
    """Draw a white line that shows where the race ends."""
    line = turtle.Turtle()
    line.penup()
    line.goto(250, 150)
    line.pendown()
    line.color("white")
    line.goto(250, -150)
    line.hideturtle()

def create_racer(racer_color, start_y):
    """Make a racer of racer_color and place it at height start_y.

    Return the turtle so it can be added to the racers list and moved later.
    """
    new_turtle = turtle.Turtle(shape="turtle")
    if hasattr(new_turtle, "turtlesize"):
        new_turtle.turtlesize(2, 2, 2)
    new_turtle.color(racer_color)
    new_turtle.penup()
    new_turtle.goto(-280, start_y)
    return new_turtle

def move_racer(racer, distance):
    """Move racer forward by distance steps."""
    racer.forward(distance)

def get_random_step():
    """Choose and return a random move between 1 and 10 steps."""
    return random.randint(1, 10)

def has_won(racer):
    """Return True if racer has crossed the finish line; otherwise return False."""
    return racer.xcor() > 230

def announce_winner(racer):
    """Print the color of the winning turtle."""
    print(f"The {racer.pencolor()} turtle won the race!")

def finish_race():
    """Keep the window open until the player clicks it."""
    screen.exitonclick()


# ==========================================
# STUDENT PLAYGROUND
# Combine your blocks here!
# ==========================================

# 1. Set up the race track
create_world("darkgreen")
draw_finish_line()

# 2. Create three racers
# The color and height at the same list number belong to the same racer.
# Add a color and a starting height in the same list spot to add a racer.
colors = ["red", "orange", "yellow"]
start_positions = [90, 0, -90]
all_turtles = []

for index in range(3):
    racer = create_racer(colors[index], start_positions[index])
    all_turtles.append(racer)

# 3. Start the race
race_is_on = True
while race_is_on:
    for racer in all_turtles:
        move_racer(racer, get_random_step())
        if has_won(racer):
            announce_winner(racer)
            race_is_on = False
            break

# 4. Keep the window open
finish_race()

# GAME IDEAS:
# Change the colors, starting positions, or random step range.
# If you add a racer, also change range(3) to match the number of racers.