import turtle
import random

# WHAT YOU'LL LEARN:
# Functions, parameters, random choices, for loops, and turning angles.
# Complexity: Level 2 - Builder (repeats drawing blocks with changing colors).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 8 (45-60 minutes)
# Goal: Students use a loop to repeat a shape and turn each time.
# Teach: Review range(), random.choice(), and how turning changes the pattern.
# Practice: Students run the circle pattern and experiment with loop count and angle.
# Check: Ask how changing the turn amount affects the final picture.

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# Learn these blocks over several lessons
# ==========================================
t = turtle.Turtle()
screen = turtle.Screen()

def create_world(background_color):
    """Set the drawing window size and its background color."""
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)

def create_character(shape_name, move_speed):
    """Choose the turtle's shape, pen width, and drawing speed."""
    t.shape(shape_name)
    t.pensize(2) 
    t.speed(move_speed)

def turn_right(angle):
    """Turn the turtle right by angle degrees."""
    t.right(angle)

def draw_square_outline(color, size):
    """Draw a square outline using four equal sides of the given size."""
    t.color(color)
    for _ in range(4):
        t.forward(size)
        t.left(90)

def draw_circle_outline(color, size):
    """Draw a circle outline using size as its radius."""
    t.color(color)
    t.circle(size)
    
def get_random_color():
    """Choose and return one color at random from the toolbox color list."""
    colors = ["red", "orange", "yellow", "green", "cyan", "magenta", "white", "pink", "lime"]
    return random.choice(colors)

def finish_drawing():
    """Keep the window open until the player clicks it."""
    screen.exitonclick()

# ==========================================
# STUDENT PLAYGROUND
# Combine your blocks here!
# ==========================================

# 1. Setup a cool dark world for glowing colors
create_world("black")
create_character("turtle", 10) 

# 2. Repeat the drawing blocks 36 times to make a circle pattern.
for i in range(36):
    
    # Grab a new color
    my_color = get_random_color()
    
    # Draw one shape
    draw_circle_outline(my_color, 100)
    
    # Turn the turtle slightly before the loop repeats
    turn_right(10)

# 3. Keep window open
finish_drawing()

# GAME IDEAS:
# Change 36 to draw more or fewer circles, or change turn_right(10).
# Try draw_square_outline(my_color, 50) instead of drawing a circle.