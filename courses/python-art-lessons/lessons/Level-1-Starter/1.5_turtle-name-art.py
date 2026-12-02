import turtle

# WHAT YOU'LL LEARN:
# Text variables, colors, coordinates, and drawing a line under your name.
# Complexity: Level 1 - Starter (basic commands and variables only).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 5 (45-60 minutes)
# Goal: Students use text and number variables to personalize a drawing.
# Teach: Show how changing my_name, colors, or the font size changes the result.
# Practice: Students make name art and draw an underline in a chosen color.
# Check: Ask which variable controls the words and which controls the text color.

# Set up the screen.
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("Turtle Name Art")
screen.bgcolor("black")

# These variables are easy to change.
my_name = "YOUR NAME"
name_color = "cyan"
line_color = "gold"

# Create the turtle that writes and draws.
t = turtle.Turtle()
t.hideturtle()
t.speed(3)
t.penup()

# Write your name in the middle of the screen.
t.goto(0, 40)
t.color(name_color)
t.write(my_name, align="center", font=("Arial", 36, "bold"))

# Draw a line under the name.
t.goto(-200, 20)
t.color(line_color)
t.pensize(5)
t.pendown()
t.forward(400)

# TRY IT:
# Replace YOUR NAME with your own name or a nickname.
# Try different name_color and line_color values.
# Change 36 to make the letters larger or smaller.

screen.exitonclick()
