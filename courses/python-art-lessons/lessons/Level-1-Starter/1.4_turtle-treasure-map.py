import turtle

# WHAT YOU'LL LEARN:
# Variables, x/y coordinates, colors, and drawing paths with goto().
# Complexity: Level 1 - Starter (a planned sequence of simple commands).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 4 (45-60 minutes)
# Goal: Students understand coordinates as places on a map.
# Teach: Demonstrate goto(x, y) and how penup/pendown control the path.
# Practice: Students follow the route and move the treasure by changing variables.
# Check: Ask students to predict which way the turtle moves when x increases.

# Set up the screen.
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("Turtle Treasure Map")
screen.bgcolor("lightyellow")

# Create the turtle that draws the map.
t = turtle.Turtle()
t.shape("turtle")
t.speed(3)
t.width(4)

# These variables mark places on the map.
start_x = -300
start_y = -180
turn_x = 0
treasure_x = 220
treasure_y = 100

# Move to the starting place without drawing.
t.penup()
t.goto(start_x, start_y)
t.pendown()
t.color("brown")

# Draw a path: go right, then up, then toward the treasure.
t.goto(turn_x, start_y)
t.goto(turn_x, treasure_y)
t.goto(treasure_x, treasure_y)

# Draw an X to mark the treasure.
t.color("red")
t.penup()
t.goto(treasure_x - 20, treasure_y - 20)
t.pendown()
t.goto(treasure_x + 20, treasure_y + 20)
t.penup()
t.goto(treasure_x - 20, treasure_y + 20)
t.pendown()
t.goto(treasure_x + 20, treasure_y - 20)

# TRY IT:
# Change the coordinate variables to make a new map route.
# Change the path color or move the treasure to a different place.

screen.exitonclick()
