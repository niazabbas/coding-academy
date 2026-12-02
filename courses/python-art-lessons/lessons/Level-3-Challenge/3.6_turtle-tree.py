import turtle

# WHAT YOU'LL LEARN:
# Functions, parameters, if statements, recursion, and a stop rule.
# Complexity: Level 3 - Challenge (draw_tree calls itself to make smaller branches).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 19 (45-60 minutes)
# Goal: Students understand recursion and why a stopping rule is necessary.
# Teach: Trace one branch call, its two smaller calls, and the if condition that stops.
# Practice: Students change the starting length or branch angle and compare trees.
# Check: Ask what would happen if the stopping condition were removed.

screen = turtle.Screen()
t = turtle.Turtle()

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# ==========================================
def create_world():
    """Set the drawing window size and its black background."""
    screen.setup(width=900, height=800)
    screen.bgcolor("black")

def create_character():
    """Choose the turtle's color and place it pointing up near the bottom."""
    t.color("lime")
    t.speed(9)
    t.left(90)
    t.penup()
    t.goto(0, -150)
    t.pendown()

def draw_tree(branch_length):
    """Draw a branch, then draw two smaller branches from its end.

    branch_length is the length of this branch. Each new branch is 15 steps
    shorter. The if statement stops when a branch is 5 steps or shorter.
    Calling draw_tree from inside itself is called recursion.
    """
    if branch_length > 5:
        # Draw this branch, then draw two shorter branches.
        t.forward(branch_length)
        t.right(25)
        draw_tree(branch_length - 15)

        t.left(50)
        draw_tree(branch_length - 15)

        # Return to where this branch started.
        t.right(25)
        t.backward(branch_length)

def finish_drawing():
    """Keep the window open until the player clicks it."""
    screen.exitonclick()


# ==========================================
# STUDENT PLAYGROUND
# Combine your blocks here!
# ==========================================
create_world()
create_character()
draw_tree(100)
finish_drawing()

# GAME IDEAS:
# Change 100 to make a bigger or smaller tree.
# Try changing the branch angle or the amount each branch shrinks.