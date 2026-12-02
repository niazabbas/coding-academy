import turtle

# WHAT YOU'LL LEARN:
# Functions, parameters, coordinates, colors, fill, and for loops.
# Complexity: Level 2 - Builder (combines drawing blocks and loops).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 7 (45-60 minutes)
# Goal: Students use functions with inputs to draw reusable shapes.
# Teach: Explain function names, parameters, and the square/triangle loops.
# Practice: Students build the house, then change colors and sizes.
# Check: Ask what changes when the size argument in draw_square changes.

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# Learn these blocks over several lessons
# ==========================================
t = turtle.Turtle()
screen = turtle.Screen()

def create_world(background_color):
    """Set the window size and choose its background color.

    background_color is the color behind the drawing. Try "black" or "lightgreen".
    """
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)

def create_character(shape_name, move_speed):
    """Choose the turtle's shape and drawing speed.

    shape_name can be "turtle" or another Turtle shape. A smaller
    move_speed changes how quickly the turtle draws; speed 0 is the fastest.
    """
    t.shape(shape_name)
    t.pensize(5)
    t.speed(move_speed)

def jump_to(x, y):
    """Move to a spot without drawing a line.

    x is the left-or-right coordinate. y is the up-or-down coordinate.
    """
    t.penup()
    t.goto(x, y)
    t.pendown()

def draw_square(color, size):
    """Draw a filled square starting where the turtle is.

    color chooses the inside color. size sets the length of each side.
    """
    t.color(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()

def draw_triangle(color, size):
    """Draw a filled triangle starting where the turtle is.

    color chooses the inside color. size sets the length of each side.
    """
    t.color(color)
    t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()
    
def finish_drawing():
    """Keep the window open until it is clicked."""
    screen.exitonclick()

# ==========================================
# STUDENT PLAYGROUND
# Combine these blocks, then change them to design your own building.
# ==========================================

# 1. Choose a background and set up the drawing turtle.
create_world("skyblue")
create_character("turtle", 3)

# 2. Move to the lower-left corner of the house base.
jump_to(-50, -50)

# 3. Draw the blue square base. Try a different color or size.
draw_square("blue", 100)

# 4. Move to the upper-left corner to start the roof.
jump_to(-50, 50)

# 5. Draw the red triangle roof. Try changing its color.
draw_triangle("red", 100)

# 6. Keep the window open so you can see your house.
finish_drawing()

# GAME IDEAS:
# Change the background, house color, or shape size.
# To add a yellow window, put these blocks before finish_drawing():
# jump_to(-20, -20)
# draw_square("yellow", 25)