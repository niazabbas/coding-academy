import turtle

# WHAT YOU'LL LEARN:
# Variables, colors, coordinates, and drawing circles with dot().
# Complexity: Level 1 - Starter (commands run in order; no loops or functions).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 2 (45-60 minutes)
# Goal: Students place colored circles using screen coordinates.
# Teach: Show how x changes left/right, y changes up/down, and dot draws a circle.
# Practice: Students build the light, then change its colors and positions.
# Check: Ask what happens when one light's y value changes.

# Set up the screen.
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("Turtle Traffic Light")
screen.bgcolor("white")

# Create the turtle that draws the traffic light.
t = turtle.Turtle()
t.speed(3)
t.width(4)

# These variables control the light size and their up/down positions.
light_size = 70
red_y = 120
yellow_y = 0
green_y = -120

# Draw the black traffic light case.
t.color("black")
t.penup()
t.goto(-60, -170)
t.pendown()
t.forward(120)
t.left(90)
t.forward(340)
t.left(90)
t.forward(120)
t.left(90)
t.forward(340)
t.left(90)

# Draw each light. dot() draws a filled circle at the turtle's position.
t.penup()
t.goto(0, red_y)
t.dot(light_size, "red")
t.goto(0, yellow_y)
t.dot(light_size, "yellow")
t.goto(0, green_y)
t.dot(light_size, "green")

# TRY IT:
# Change the light colors or move the lights by changing red_y, yellow_y, green_y.
# Change light_size to make all three lights bigger or smaller.

screen.exitonclick()
