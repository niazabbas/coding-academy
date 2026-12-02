import turtle

# WHAT YOU'LL LEARN:
# Functions, variables, coordinates, loops, if/elif choices, and mouse clicks.
# Complexity: Level 3 - Challenge (an interactive game with mouse events).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 15 (45-60 minutes)
# Goal: Students use click coordinates and if/elif to choose an action.
# Teach: Show the button rectangles and explain how x and y identify a click.
# Practice: Students click both buttons, then move or resize them.
# Check: Ask how handle_click knows which shape to draw.

screen = turtle.Screen()
artist = turtle.Turtle()
writer = turtle.Turtle()

# These numbers control where the buttons appear on the screen.
BLUE_BUTTON_X = -250
BLUE_BUTTON_Y = 200
RED_BUTTON_X = 150
RED_BUTTON_Y = 200

# These numbers control the size of both buttons and their click areas.
BUTTON_WIDTH = 100
BUTTON_HEIGHT = 50

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# ==========================================

def create_world(background_color):
    """Set the window size, background color, and title.

    Change background_color to give the game a different background.
    """
    screen.setup(600, 600)
    screen.bgcolor(background_color)
    screen.title("My Python Shape Buttons")

def prepare_tools():
    """Prepare the artist and writer turtles before the game starts.

    The artist draws shapes. The writer displays a message below them.
    """
    artist.hideturtle()
    artist.speed(0)
    writer.hideturtle()
    writer.penup()
    writer.goto(0, -200)

def clear_artwork():
    """Erase the previous shape and message from the screen."""
    artist.clear()
    writer.clear()

def draw_square():
    """Draw a blue square and tell the player which button was clicked.

    The loop repeats four times, once for each side of the square.
    """
    clear_artwork()
    artist.penup()
    artist.goto(-50, -50)
    artist.pendown()
    artist.color("blue")
    writer.write("You clicked the Blue Square!", align="center", font=("Arial", 16, "bold"))
    for _ in range(4):
        artist.forward(100)
        artist.left(90)

def draw_circle():
    """Draw a red circle and tell the player which button was clicked."""
    clear_artwork()
    artist.penup()
    artist.goto(0, -50)
    artist.pendown()
    artist.color("red")
    writer.write("You clicked the Red Circle!", align="center", font=("Arial", 16, "bold"))
    artist.circle(60)

def handle_click(x, y):
    """Check where the screen was clicked and choose a drawing block.

    x is the left-or-right position; y is the up-or-down position.
    If the click is inside a button's rectangle, draw that button's shape.
    """
    if (BLUE_BUTTON_X < x < BLUE_BUTTON_X + BUTTON_WIDTH
            and BLUE_BUTTON_Y < y < BLUE_BUTTON_Y + BUTTON_HEIGHT):
        draw_square()
    elif (RED_BUTTON_X < x < RED_BUTTON_X + BUTTON_WIDTH
            and RED_BUTTON_Y < y < RED_BUTTON_Y + BUTTON_HEIGHT):
        draw_circle()

def create_button(color, x, y):
    """Draw a filled rectangle button at position (x, y).

    color chooses the button color. x and y choose its bottom-left corner.
    """
    button = turtle.Turtle()
    button.speed(0)
    button.penup()
    button.color(color)
    button.goto(x, y)
    button.begin_fill()
    for _ in range(2):
        button.forward(BUTTON_WIDTH)
        button.left(90)
        button.forward(BUTTON_HEIGHT)
        button.left(90)
    button.end_fill()
    button.hideturtle()

def finish_drawing():
    """Keep the window open and ready to receive mouse clicks."""
    screen.mainloop()

# ==========================================
# STUDENT PLAYGROUND
# Combine these blocks, then change them to make your own button game!
# ==========================================

# Try a different background color.
create_world("white")
prepare_tools()

# Change button colors or positions to customize the controls.
create_button("blue", BLUE_BUTTON_X, BLUE_BUTTON_Y)
create_button("red", RED_BUTTON_X, RED_BUTTON_Y)

# Connect screen clicks to the block that chooses which shape to draw.
screen.onclick(handle_click)
print("Click the colored rectangles at the top!")
finish_drawing()

# GAME IDEAS:
# Change BUTTON_WIDTH and BUTTON_HEIGHT to make different-sized buttons.
# Add a new draw function, button, and click area to create another shape.