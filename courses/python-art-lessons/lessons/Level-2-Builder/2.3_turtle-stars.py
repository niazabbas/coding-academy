import turtle
import random

# WHAT YOU'LL LEARN:
# Functions, variables, random choices, for loops, and drawing a filled shape.
# Complexity: Level 2 - Builder (combines random choices with a repeated drawing loop).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 9 (45-60 minutes)
# Goal: Students combine helper functions with random values in a loop.
# Teach: Trace how each loop chooses a color, size, and new position.
# Practice: Students create a night sky, then change star count and size range.
# Check: Ask which block chooses a random size and where its limits come from.

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# Learn these blocks over several lessons
# ==========================================
t = turtle.Turtle()
screen = turtle.Screen()

def create_world(background_color):
    """Set the window size and choose its background color."""
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)

def create_character(shape_name, move_speed):
    """Choose the turtle's shape, pen width, and drawing speed."""
    t.shape(shape_name)
    t.pensize(2) 
    t.speed(move_speed)

def jump_to_random_place():
    """Lift the pen, move to a random screen position, and lower the pen."""
    t.penup()
    # Our screen is 800 wide (-400 to 400) and 600 high (-300 to 300)
    # We keep it slightly away from the absolute edge
    random_x = random.randint(-380, 380)
    random_y = random.randint(-280, 280)
    t.goto(random_x, random_y)
    t.pendown()

def get_random_star_color():
    """Choose and return one color at random for a star."""
    colors = ["white", "yellow", "gold", "light blue", "cyan", "light pink"]
    return random.choice(colors)

def get_random_size(min_size, max_size):
    """Choose and return a random star size between min_size and max_size."""
    return random.randint(min_size, max_size)

def draw_star(color, size):
    """Draw a filled five-point star in color, using size for each side."""
    t.color(color)
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144) # 144 degrees makes the perfect 5-point star!
    t.end_fill()

def finish_drawing():
    """Keep the window open until the player clicks it."""
    screen.exitonclick()

# ==========================================
# STUDENT PLAYGROUND
# Combine your blocks here!
# ==========================================

# 1. Setup the dark night sky
create_world("black")
create_character("turtle", 0) 

# 2. Repeat the star-making blocks 50 times.
for i in range(50):
    
    # Grab random details for THIS specific star
    my_color = get_random_star_color()
    my_size = get_random_size(10, 40)
    
    # Teleport to a new spot and draw it
    jump_to_random_place()
    draw_star(my_color, my_size)

# 3. Keep window open
finish_drawing()

# GAME IDEAS:
# Change 50 to make more or fewer stars.
# Change 10 and 40 to make the stars smaller or larger.
# Add another color to the list inside get_random_star_color().