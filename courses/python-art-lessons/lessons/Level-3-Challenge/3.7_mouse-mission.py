import turtle
import random

# WHAT YOU'LL LEARN:
# Mouse aiming, left-clicking, screen coordinates, if statements, and score lists.
# Complexity: Level 3 - Challenge (the game responds to mouse clicks).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 20 (45-60 minutes)
# Goal: Students practice moving the pointer and clicking a target accurately.
# Teach: Model moving to the planet, clicking once, and reading the on-screen feedback.
# Practice: Partners take equal turns and compare their scores.
# Check: Ask what makes a click count as a hit and how the scores are compared.

screen = turtle.Screen()
planet = turtle.Turtle()
words = turtle.Turtle()
button = turtle.Turtle()
reset_button = turtle.Turtle()

# ==========================================
# TEACHER'S TOOLBOX (The "Game Blocks")
# ==========================================
# Change these colors to give the game a new look.
background_color = "midnightblue"
text_color = "white"
button_color = "purple"
reset_button_color = "firebrick"
star_color = "white"
planet_colors = ["gold", "tomato", "limegreen", "deepskyblue", "hotpink"]
player_colors = ["hotpink", "orange"]

players = ["Player 1", "Player 2"]
scores = [0, 0]
current_player = 0
clicks_taken = 0
clicks_per_turn = 10
planet_x = 0
planet_y = 0
planet_radius = 42
game_is_over = False
message = "Move the mouse to the planet and left-click it!"


def set_up_game():
    """Set the window colors and prepare the drawing turtles."""
    screen.setup(width=800, height=600)
    screen.title("Space Mouse Mission")
    screen.bgcolor(background_color)

    planet.hideturtle()
    planet.speed(0)
    planet.penup()

    words.hideturtle()
    words.speed(0)
    words.penup()
    words.color(text_color)

    button.hideturtle()
    button.speed(0)
    button.penup()

    reset_button.hideturtle()
    reset_button.speed(0)
    reset_button.penup()


def draw_pass_button():
    """Draw the button players click after using all their tries."""
    button.clear()
    button.goto(-150, -285)
    button.color(button_color)
    button.begin_fill()
    button.pendown()
    button.forward(300)
    button.left(90)
    button.forward(65)
    button.left(90)
    button.forward(300)
    button.left(90)
    button.forward(65)
    button.left(90)
    button.end_fill()
    button.penup()


def draw_reset_button():
    """Draw a reset button in the upper-right corner."""
    reset_button.clear()
    reset_button.goto(250, 200)
    reset_button.color(reset_button_color)
    reset_button.begin_fill()
    reset_button.pendown()
    reset_button.forward(120)
    reset_button.left(90)
    reset_button.forward(45)
    reset_button.left(90)
    reset_button.forward(120)
    reset_button.left(90)
    reset_button.forward(45)
    reset_button.left(90)
    reset_button.end_fill()
    reset_button.penup()
    reset_button.goto(310, 213)
    reset_button.color(text_color)
    reset_button.write("RESET", align="center", font=("Arial", 14, "bold"))


def place_planet():
    """Put a colorful planet in a random place on the screen."""
    global planet_x, planet_y

    planet.clear()
    planet_x = random.randint(-300, 300)
    planet_y = random.randint(-100, 100)
    planet_color = random.choice(planet_colors)

    planet.goto(planet_x, planet_y - planet_radius)
    planet.setheading(0)
    planet.color(planet_color)
    planet.pendown()
    planet.begin_fill()
    planet.circle(planet_radius)
    planet.end_fill()
    planet.penup()

    planet.goto(planet_x - 12, planet_y - 15)
    planet.color(star_color)
    planet.write("*", align="center", font=("Arial", 24, "bold"))


def show_game_info():
    """Show whose turn it is, their tries, the scores, and a helpful message."""
    words.clear()
    words.color(text_color)
    words.goto(-370, 250)
    words.write("SPACE MOUSE MISSION", font=("Arial", 22, "bold"))

    if not game_is_over:
        words.goto(-370, 210)
        words.color(player_colors[current_player])
        words.write(f"{players[current_player]}'s turn", font=("Arial", 16, "bold"))
        words.color(text_color)
        words.goto(-370, 180)
        words.write(f"Clicks left: {clicks_per_turn - clicks_taken}", font=("Arial", 14, "normal"))
        words.goto(-370, 150)
        words.color(text_color)
        words.write(f"{players[0]}:", font=("Arial", 14, "normal"))
        words.goto(-275, 150)
        words.color(player_colors[0])
        words.write(str(scores[0]), font=("Arial", 14, "bold"))
        words.goto(-180, 150)
        words.color(text_color)
        words.write(f"{players[1]}:", font=("Arial", 14, "normal"))
        words.goto(-85, 150)
        words.color(player_colors[1])
        words.write(str(scores[1]), font=("Arial", 14, "bold"))
        words.color(text_color)
        words.goto(-370, -185)
        words.write(message, font=("Arial", 14, "normal"))
        words.goto(0, -267)
        words.write("PASS THE MOUSE", align="center", font=("Arial", 14, "bold"))


def show_final_scores():
    """Show both scores and announce the winner or a tie."""
    global game_is_over

    game_is_over = True
    planet.clear()
    button.clear()
    words.clear()
    words.color(text_color)
    words.goto(-150, 100)
    words.write("MISSION COMPLETE!", font=("Arial", 24, "bold"))
    words.goto(-150, 40)
    words.color(text_color)
    words.write(f"{players[0]}:", font=("Arial", 18, "normal"))
    words.goto(100, 40)
    words.color(player_colors[0])
    words.write(f"{scores[0]} points", font=("Arial", 18, "bold"))
    words.goto(-150, 0)
    words.color(text_color)
    words.write(f"{players[1]}:", font=("Arial", 18, "normal"))
    words.goto(100, 0)
    words.color(player_colors[1])
    words.write(f"{scores[1]} points", font=("Arial", 18, "bold"))

    words.goto(-150, -60)
    words.color(text_color)
    if scores[0] > scores[1]:
        words.write(f"{players[0]} wins! Great aiming!", font=("Arial", 18, "bold"))
    elif scores[1] > scores[0]:
        words.write(f"{players[1]} wins! Great aiming!", font=("Arial", 18, "bold"))
    else:
        words.write("It's a tie! Great teamwork!", font=("Arial", 18, "bold"))


def pass_the_mouse():
    """Start the next player's turn, or show the final scores."""
    global current_player, clicks_taken, message

    current_player = current_player + 1
    if current_player == len(players):
        show_final_scores()
    else:
        clicks_taken = 0
        message = "Your turn! Aim for the planet and click."
        place_planet()
        show_game_info()


def reset_game():
    """Start a new game with both scores and turns set back to zero."""
    global current_player, clicks_taken, game_is_over, message

    scores[0] = 0
    scores[1] = 0
    current_player = 0
    clicks_taken = 0
    game_is_over = False
    message = "Fresh start! Aim for the planet and click."
    draw_pass_button()
    place_planet()
    show_game_info()


def handle_mouse_click(x, y):
    """Check whether the click hit the planet or the pass button."""
    global clicks_taken, message

    # Reset is available during the game and after the final scores appear.
    if 250 <= x <= 370 and 200 <= y <= 245:
        reset_game()
        return

    if game_is_over:
        return

    # The pass button is at the bottom of the screen.
    if -150 <= x <= 150 and -285 <= y <= -220:
        if clicks_taken == clicks_per_turn:
            pass_the_mouse()
        else:
            message = "Use all 10 clicks before passing the mouse."
            show_game_info()
        return

    if clicks_taken == clicks_per_turn:
        message = "Turn done! Click PASS THE MOUSE."
        show_game_info()
        return

    # This square around the planet makes a simple target area to aim for.
    if (abs(x - planet_x) <= planet_radius
            and abs(y - planet_y) <= planet_radius):
        scores[current_player] = scores[current_player] + 1
        message = "Nice click! You caught a space planet!"
    else:
        message = "Miss! Aim carefully for the next planet."

    clicks_taken = clicks_taken + 1
    if clicks_taken == clicks_per_turn:
        planet.clear()
        message = "Turn done! Click PASS THE MOUSE."
    else:
        place_planet()

    show_game_info()


def start_listening_for_clicks():
    """Tell the screen to send every mouse click to handle_mouse_click."""
    screen.onclick(handle_mouse_click)


def finish_game():
    """Keep the game open so players can take their turns."""
    screen.mainloop()


# ==========================================
# STUDENT PLAYGROUND
# Change player names and try to beat each other's scores!
# ==========================================
set_up_game()
draw_pass_button()
draw_reset_button()
place_planet()
show_game_info()
start_listening_for_clicks()
print("Move the mouse and left-click the planets. Each player gets 10 clicks!")
finish_game()
