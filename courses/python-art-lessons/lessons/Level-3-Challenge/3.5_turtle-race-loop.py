import turtle
import random

# WHAT YOU'LL LEARN:
# Functions, variables, lists, random numbers, if statements, timers, and key events.
# Complexity: Level 3 - Challenge (the race responds while it is running).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 18 (45-60 minutes)
# Goal: Students explore timers, changing game state, and restarting an event-driven game.
# Teach: Step through one race turn, the finish check, and the next timer call.
# Practice: Students restart during a race and identify which variables change.
# Check: Ask why the timer is used instead of moving every turtle in one tight loop.

# ==========================================
# TEACHER'S TOOLBOX (The "Scratch Blocks")
# Learn these blocks over several lessons
# ==========================================
screen = turtle.Screen()
# These lists hold the racers and where each one starts.
racers = []
start_positions = []
# This turtle draws the winner's message and firework.
celebration = None
# These variables remember which move comes next and whether the race is running.
race_turn = 0
race_is_running = False

# LESSON 1: Set up the track and racers
def create_world(background_color):
    """Create the race window and choose its background color.

    Change background_color to try a different track color.
    """
    screen.setup(width=800, height=600)
    screen.bgcolor(background_color)

def draw_finish_line():
    """Draw a white finish line on the right side of the track."""
    referee = turtle.Turtle()
    referee.speed(0)
    referee.penup()
    referee.goto(300, 200) # Go to top right
    referee.pendown()
    referee.pensize(10)
    referee.right(90)
    referee.forward(400) # Draw down
    referee.hideturtle()

def create_racer(racer_color, start_y):
    """Make a racer, choose its color, and place it at the start.

    racer_color is the turtle's color. start_y is its up-or-down position.
    The new turtle is returned so the student section can save it.
    """
    t = turtle.Turtle()
    t.shape("turtle")
    t.color(racer_color)
    # hasattr checks whether this Turtle version can change the turtle's size.
    if hasattr(t, "shapesize"):
        t.shapesize(2) # Make them big and easy to see!
    t.penup()
    t.goto(-350, start_y)
    t.pendown()
    return t

def move_forward(racer, distance):
    """Move racer forward by distance steps."""
    racer.forward(distance)

def get_random_step():
    """Choose and return a random move between 1 and 15 steps."""
    return random.randint(1, 15)

# LESSON 2: Celebrate the winner and reset the racers
def celebrate_winner(racer_color):
    """Write the winner's color and draw a gold firework beside it."""
    celebration.clear()
    celebration.color(racer_color)
    celebration.goto(-180, 245)
    celebration.write(
        f"Congratulations, {racer_color} turtle wins!",
        align="center",
        font=("Arial", 20, "bold"),
    )

    firework_x = 120
    firework_y = 245
    for angle in range(0, 360, 30):
        celebration.goto(firework_x, firework_y)
        celebration.setheading(angle)
        celebration.color("gold")
        celebration.pensize(3)
        celebration.pendown()
        celebration.forward(40)
        celebration.penup()

def reset_racer(racer, start_y):
    """Clear racer’s old trail and put it back at its starting position."""
    racer.clear()
    racer.penup()
    racer.goto(-350, start_y)
    racer.setheading(0)
    racer.pendown()

# LESSON 3: Animate the race and listen for a restart key
def race_step():
    """Move the next racer, check for a winner, then schedule another turn.

    The timer pauses between moves so the screen can respond to key presses.
    """
    # global lets this block change the race counters at the top.
    global race_turn, race_is_running

    if not race_is_running:
        return

    # The remainder (%) makes racers take turns: 0, 1, 2, then repeat.
    racer_index = race_turn % len(racers)
    racer = racers[racer_index]
    racer_color = racer.pencolor()
    try:
        move_forward(racer, get_random_step())
    except Exception as error:
        # Stop quietly if the window closes; Turtle versions use different error names.
        if error.__class__.__name__ not in ("Terminator", "TclError"):
            raise
        race_is_running = False
        return

    if racer.position()[0] >= 300:
        race_is_running = False
        celebrate_winner(racer_color)
        return

    race_turn += 1
    if race_turn < 100 * len(racers):
        # The timer gives the screen time to notice key presses.
        screen.ontimer(race_step, 50)
    else:
        race_is_running = False

def start_race():
    """Put every racer back at the start and begin or restart the race."""
    global race_turn, race_is_running

    race_was_running = race_is_running
    race_turn = 0
    celebration.clear()
    for index in range(len(racers)):
        reset_racer(racers[index], start_positions[index])

    # If the race is running, its waiting timer will continue from the start.
    # This avoids starting two timers at once.
    if not race_was_running:
        race_is_running = True
        race_step()

def listen_for_restart():
    """Connect keyboard input to the start_race block."""
    # Keyboard commands differ a little between Turtle versions.
    if hasattr(screen, "listen"):
        screen.listen()

    if hasattr(screen, "onkeypress"):
        # This version can use one command to listen for any key.
        screen.onkeypress(start_race)
    elif hasattr(screen, "onkey"):
        # This version needs a separate name for each key we want to listen for.
        for key_code in range(32, 127):
            screen.onkey(start_race, chr(key_code))
        for key_value in ("Left", "Right", "Up", "Down", "Return", "Escape"):
            screen.onkey(start_race, key_value)

def finish_drawing():
    """Keep the race window open so we can see the result."""
    # Some Turtle versions start the window loop automatically.
    if hasattr(screen, "mainloop"):
        screen.mainloop()


# ==========================================
# STUDENT PLAYGROUND
# Change these choices and combine the blocks to make your own race.
# ==========================================

# 1. Set up the track. Try changing "sandybrown" to another color.
create_world("sandybrown")
draw_finish_line()

# 2. Create our racers (color, starting height)
# Each starting position matches its racer in the same list spot.
# Try changing the colors or heights to make your own team.
start_positions = [100, 0, -100]
turtle_1 = create_racer("red", start_positions[0])
turtle_2 = create_racer("blue", start_positions[1])
turtle_3 = create_racer("green", start_positions[2])
racers = [turtle_1, turtle_2, turtle_3]

# This extra turtle writes the winner message and draws the firework.
celebration = turtle.Turtle()
celebration.hideturtle()
celebration.penup()
celebration.speed(0)

# 3. Connect the restart key, then start the race.
listen_for_restart()
start_race()
finish_drawing()

# GAME IDEAS:
# Change the random step range to make the race faster or slower.
# To add a racer, make one with create_racer(), then add it to racers and add
# its height in the same list position in start_positions.
# Try move_forward(turtle_1, 20) in a loop to make a moving game.