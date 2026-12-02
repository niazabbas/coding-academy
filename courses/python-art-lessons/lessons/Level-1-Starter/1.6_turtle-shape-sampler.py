import turtle

# WHAT YOU'LL LEARN:
# Variables, colors, coordinates, angles, and drawing different shapes.
# Complexity: Level 1 - Starter (straightforward drawing commands; no loops).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 6 (45-60 minutes)
# Goal: Students compare how turns make different shapes.
# Teach: Model square turns of 90 degrees, triangle turns of 120, and circle(radius).
# Practice: Students change the shape sizes, colors, and starting positions.
# Check: Ask why the square and triangle use different turn amounts.

# Set up the screen.
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("Turtle Shape Sampler")
screen.bgcolor("white")

# Create the turtle that draws the shapes.
t = turtle.Turtle()
t.shape("turtle")
t.speed(3)
t.width(4)

# These variables control the size and color of the shapes.
square_size = 100
triangle_size = 100
circle_radius = 50

# Draw a blue square.
t.color("blue")
t.penup()
t.goto(-280, -50)
t.pendown()
t.forward(square_size)
t.left(90)
t.forward(square_size)
t.left(90)
t.forward(square_size)
t.left(90)
t.forward(square_size)
t.left(90)

# Draw a red triangle.
t.color("red")
t.penup()
t.goto(-50, -50)
t.pendown()
t.forward(triangle_size)
t.left(120)
t.forward(triangle_size)
t.left(120)
t.forward(triangle_size)
t.left(120)

# Draw a green circle.
t.color("green")
t.penup()
t.goto(180, -50)
t.pendown()
t.circle(circle_radius)

# TRY IT:
# Change the shape colors or sizes.
# Move a shape by changing the numbers in goto().
# Notice how the triangle's 120-degree turns differ from the square's 90-degree turns.

screen.exitonclick()
