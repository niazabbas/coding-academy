import turtle

# WHAT YOU'LL LEARN:
# Variables, colors, coordinates, pen up/down, and drawing shapes in order.
# Complexity: Level 1 - Starter (basic commands only; no loops or functions).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 3 (45-60 minutes)
# Goal: Students combine simple shapes into a picture.
# Teach: Review forward/turn commands and show how penup and goto reposition the turtle.
# Practice: Students draw the rocket body, nose, and window, then customize colors.
# Check: Ask students how to move the window without drawing a connecting line.

# Set up the screen.
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("Turtle Rocket")
screen.bgcolor("midnightblue")

# Create the turtle that draws the rocket.
t = turtle.Turtle()
t.shape("turtle")
t.speed(3)
t.width(4)

# These variables let you change the rocket's colors and size.
body_color = "silver"
nose_color = "red"
body_width = 80
body_height = 140
nose_size = 80

# Draw the rectangle body, one side and turn at a time.
t.color(body_color)
t.penup()
t.goto(-40, -100)
t.pendown()
t.forward(body_width)
t.left(90)
t.forward(body_height)
t.left(90)
t.forward(body_width)
t.left(90)
t.forward(body_height)
t.left(90)

# Move to the top-left corner without drawing a line.
t.penup()
t.goto(-40, 40)
t.pendown()

# Draw a triangle nose on top of the rocket.
t.color(nose_color)
t.forward(nose_size)
t.left(120)
t.forward(nose_size)
t.left(120)
t.forward(nose_size)
t.left(120)

# Draw a round blue window.
t.penup()
t.goto(0, -20)
t.dot(30, "deepskyblue")

# TRY IT:
# Change body_color, nose_color, or body_height.
# Move the window by changing the numbers in goto().

screen.exitonclick()
