import turtle

# WHAT YOU'LL LEARN:
# Functions, movement commands, keyboard events, and connecting keys to actions.
# Complexity: Level 3 - Challenge (the program reacts to keyboard input).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 14 (45-60 minutes)
# Goal: Students connect keyboard keys to functions.
# Teach: Explain that the screen waits for a key and then calls its matching block.
# Practice: Students draw with the arrows and change movement or turn amounts.
# Check: Ask which function runs when the Up Arrow is pressed.

screen = turtle.Screen()
t = turtle.Turtle()
reset_button = turtle.Turtle()

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# ==========================================
def create_world():
    """Set the window size, title, and white background."""
    screen.setup(width=800, height=600)
    screen.title("My Python Etch-a-Sketch")
    screen.bgcolor("white")

def create_character():
    """Choose the drawing turtle's shape, color, speed, and pen width."""
    if hasattr(t, "turtlesize"):
        t.turtlesize(3, 3, 3)
    t.shape("turtle")
    t.color("blue")
    t.speed(0)
    t.width(3)

def move_forward():
    """Move the turtle forward."""
    t.forward(25)

def move_backward():
    """Move the turtle backward."""
    t.backward(25)

def handle_up_key(event):
    """Move forward; hold Shift to move without drawing."""
    if event.state & 1:
        t.penup()
        move_forward()
        t.pendown()
    else:
        move_forward()

def handle_down_key(event):
    """Move backward; hold Shift to move without drawing."""
    if event.state & 1:
        t.penup()
        move_backward()
        t.pendown()
    else:
        move_backward()

def turn_left():
    """Turn the turtle left."""
    t.left(25)

def turn_right():
    """Turn the turtle right."""
    t.right(25)

def clear_screen():
    """Erase the lines and return the turtle to the center of the screen."""
    t.clear()
    t.penup()
    t.home()
    t.pendown()

def draw_reset_button():
    """Draw a reset button in the upper-right corner."""
    reset_button.hideturtle()
    reset_button.speed(0)
    reset_button.penup()
    reset_button.goto(270, 230)
    reset_button.color("lightgray")
    reset_button.begin_fill()
    reset_button.pendown()
    reset_button.forward(100)
    reset_button.left(90)
    reset_button.forward(40)
    reset_button.left(90)
    reset_button.forward(100)
    reset_button.left(90)
    reset_button.forward(40)
    reset_button.left(90)
    reset_button.end_fill()
    reset_button.penup()
    reset_button.goto(320, 242)
    reset_button.color("black")
    reset_button.write("RESET", align="center", font=("Arial", 12, "bold"))

def handle_mouse_click(x, y):
    """Clear the drawing if the reset button was clicked."""
    if 270 <= x <= 370 and 230 <= y <= 270:
        clear_screen()

def connect_keys():
    """Tell the screen which drawing block to run for each key.

    Arrow keys draw while moving. Shift+arrow keys move or turn without drawing.
    The c key clears the drawing.
    """
    if hasattr(screen, "listen"):
        screen.listen()

    if hasattr(screen, "onkey"):
        screen.onkey(turn_left, "Left")
        screen.onkey(turn_right, "Right")
        screen.onkey(clear_screen, "c")

    # One handler checks whether Shift is held, so Up/Down cannot trigger twice.
    if hasattr(screen, "getcanvas"):
        canvas = screen.getcanvas()
        if hasattr(canvas, "bind"):
            canvas.bind("<KeyPress-Up>", handle_up_key)
            canvas.bind("<KeyPress-Down>", handle_down_key)
        elif hasattr(screen, "onkey"):
            screen.onkey(move_forward, "Up")
            screen.onkey(move_backward, "Down")
    elif hasattr(screen, "onkey"):
        screen.onkey(move_forward, "Up")
        screen.onkey(move_backward, "Down")

def finish_drawing():
    """Keep the window open so it can listen for key presses."""
    if hasattr(screen, "mainloop"):
        screen.mainloop()

def connect_mouse():
    """Connect mouse clicks to the reset button."""
    screen.onclick(handle_mouse_click)

# ==========================================
# STUDENT PLAYGROUND
# Combine your blocks here!
# ==========================================
create_world()
create_character()
draw_reset_button()
connect_keys()
connect_mouse()

print("Arrow Keys draw; Shift+Arrow Keys move without drawing. Press C or click RESET to clear.")
finish_drawing()

# GAME IDEAS:
# Change 25 in the movement blocks to make the turtle move farther or less.
# Change the turn amount to make sharper or gentler turns.
# Add a new action function, then connect it to a key in connect_keys().