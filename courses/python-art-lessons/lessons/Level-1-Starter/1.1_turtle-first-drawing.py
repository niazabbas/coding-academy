import turtle

# WHAT YOU'LL LEARN:
# Variables, colors, coordinates, and putting commands in the right order.
# Complexity: Level 1 - Starter (basic commands only; no loops or functions).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 1 (45-60 minutes)
# Goal: Students run simple Turtle commands in the correct order.
# Teach: Demo forward, turn, pen up/down, goto, and the size/color variables.
# Practice: Students draw the house, then change its colors or sizes.
# Check: Ask students to point out which command moves without drawing.

# ==========================================
# FIRST TURTLE COMMANDS
# These commands are your first drawing blocks.
# ==========================================
# t.forward(number) moves the turtle forward.
# t.left(number) turns the turtle left by that many degrees.
# t.penup() lets the turtle move without drawing.
# t.pendown() makes the turtle draw again.
# t.goto(x, y) moves the turtle to a screen position.

# ==========================================
# STUDENT DRAWING
# Follow the commands from top to bottom.
# ==========================================
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("My First Turtle Drawing")
screen.bgcolor("skyblue")

t = turtle.Turtle()
t.shape("turtle")
t.speed(3)

# These variables let you change the house without changing every command.
square_size = 100
square_color = "blue"
roof_size = 100
roof_color = "red"

# Draw the square base, one side and turn at a time.
t.color(square_color)
t.penup()
t.goto(-50, -50)
t.pendown()
t.forward(square_size)
t.left(90)
t.forward(square_size)
t.left(90)
t.forward(square_size)
t.left(90)
t.forward(square_size)
t.left(90)

# Move to the top-left corner without drawing a line.
t.penup()
t.goto(-50, 50)
t.pendown()

# Draw the triangle roof, one side and turn at a time.
t.color(roof_color)
t.forward(roof_size)
t.left(120)
t.forward(roof_size)
t.left(120)
t.forward(roof_size)
t.left(120)

# TRY IT:
# Change square_color or roof_color to another color.
# Change square_size or roof_size and see what happens.
# Add more penup(), goto(), pendown(), and drawing commands to add a door.

screen.exitonclick()
