import turtle

# WHAT YOU'LL LEARN:
# Mouse clicks, coordinates, lists, functions, if statements, and checking a board.
# Complexity: Level 3 - Challenge (two players take turns and the game checks for a winner).
# Scale: Level 1 = Starter, Level 2 = Builder, Level 3 = Challenge.
#
# TEACHER WEEK PLAN - WEEK 21 (45-60 minutes)
# Goal: Students play a two-player game using mouse clicks and a 2D list.
# Teach: Show how a click becomes a row and column, then how three marks make a line.
# Practice: Partners play several rounds and keep a running match score.
# Check: Ask students how the game knows a square is taken or a player has won.

screen = turtle.Screen()
grid_drawer = turtle.Turtle()
mark_drawer = turtle.Turtle()
words = turtle.Turtle()
round_button = turtle.Turtle()

# ==========================================
# TEACHER'S TOOLBOX (The "Game Blocks")
# ==========================================
# Change these colors to customize the game.
background_color = "midnightblue"
text_color = "white"
grid_color = "white"
x_color = "hotpink"
o_color = "deepskyblue"
button_color = "purple"

# Replace these with the players' names.
x_player_name = "Niaz"
o_player_name = "Mama"

# The board has 3 rows and 3 columns. Empty squares hold an empty string.
board = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""],
]
scores = [0, 0]
current_symbol = "X"
game_is_over = False
message = "X goes first! Click an empty square."

BOARD_LEFT = -150
BOARD_BOTTOM = -150
CELL_SIZE = 100


def set_up_game():
    """Set the window color and prepare the turtles that draw the game."""
    screen.setup(width=800, height=600)
    screen.title("Turtle Tic-Tac-Toe")
    screen.bgcolor(background_color)

    grid_drawer.hideturtle()
    grid_drawer.speed(0)
    mark_drawer.hideturtle()
    mark_drawer.speed(0)
    words.hideturtle()
    words.speed(0)
    words.penup()
    round_button.hideturtle()
    round_button.speed(0)
    round_button.penup()


def draw_board():
    """Draw two lines each way to make nine squares."""
    grid_drawer.clear()
    grid_drawer.color(grid_color)
    grid_drawer.pensize(5)

    for line_position in [-50, 50]:
        grid_drawer.penup()
        grid_drawer.goto(line_position, BOARD_BOTTOM)
        grid_drawer.pendown()
        grid_drawer.goto(line_position, BOARD_BOTTOM + 3 * CELL_SIZE)

    for line_position in [-50, 50]:
        grid_drawer.penup()
        grid_drawer.goto(BOARD_LEFT, line_position)
        grid_drawer.pendown()
        grid_drawer.goto(BOARD_LEFT + 3 * CELL_SIZE, line_position)

    grid_drawer.penup()


def draw_new_round_button():
    """Draw the button that clears the board but keeps the match score."""
    round_button.clear()
    round_button.goto(-110, -285)
    round_button.color(button_color)
    round_button.begin_fill()
    round_button.pendown()
    round_button.forward(220)
    round_button.left(90)
    round_button.forward(50)
    round_button.left(90)
    round_button.forward(220)
    round_button.left(90)
    round_button.forward(50)
    round_button.left(90)
    round_button.end_fill()
    round_button.penup()


def show_game_info():
    """Show the instructions, whose turn it is, and the match score."""
    words.clear()
    words.color(text_color)
    words.goto(-370, 250)
    words.write("TURTLE TIC-TAC-TOE", font=("Arial", 22, "bold"))

    words.goto(-370, 215)
    words.color(text_color)
    words.write(f"{x_player_name} (X):", font=("Arial", 14, "normal"))
    words.goto(-170, 215)
    words.color(x_color)
    words.write(str(scores[0]), font=("Arial", 16, "bold"))
    words.goto(-370, 190)
    words.color(text_color)
    words.write(f"{o_player_name} (O):", font=("Arial", 14, "normal"))
    words.goto(-170, 190)
    words.color(o_color)
    words.write(str(scores[1]), font=("Arial", 16, "bold"))

    if not game_is_over:
        words.goto(200, 215)
        if current_symbol == "X":
            words.color(x_color)
            turn_name = x_player_name
        else:
            words.color(o_color)
            turn_name = o_player_name
        words.write(f"Turn: {current_symbol} - {turn_name}", font=("Arial", 14, "bold"))

    words.goto(-370, -205)
    words.color(text_color)
    words.write(message, font=("Arial", 14, "normal"))
    words.goto(0, -270)
    words.write("NEW ROUND", align="center", font=("Arial", 14, "bold"))


# ==========================================
# STUDENT SHAPE WORKSHOP
# Change these blocks to design your own X and O.
# ==========================================
def draw_x(center_x, center_y):
    """Draw an X centered at the given screen position."""
    mark_drawer.penup()
    mark_drawer.color(x_color)
    mark_drawer.pensize(8)
    mark_drawer.goto(center_x - 25, center_y - 25)
    mark_drawer.pendown()
    mark_drawer.goto(center_x + 25, center_y + 25)
    mark_drawer.penup()
    mark_drawer.goto(center_x - 25, center_y + 25)
    mark_drawer.pendown()
    mark_drawer.goto(center_x + 25, center_y - 25)
    mark_drawer.penup()


def draw_o(center_x, center_y):
    """Draw an O centered at the given screen position."""
    mark_drawer.penup()
    mark_drawer.color(o_color)
    mark_drawer.pensize(8)
    mark_drawer.goto(center_x, center_y - 30)
    mark_drawer.setheading(0)
    mark_drawer.pendown()
    mark_drawer.circle(30)
    mark_drawer.penup()


def draw_mark(row, column, symbol):
    """Find the center of a square and call the matching shape block."""
    center_x = BOARD_LEFT + column * CELL_SIZE + CELL_SIZE / 2
    center_y = BOARD_BOTTOM + (2 - row) * CELL_SIZE + CELL_SIZE / 2

    if symbol == "X":
        draw_x(center_x, center_y)
    else:
        draw_o(center_x, center_y)


def has_winner(symbol):
    """Return True if symbol fills a row, column, or diagonal."""
    for number in range(3):
        if (board[number][0] == symbol
                and board[number][1] == symbol
                and board[number][2] == symbol):
            return True

        if (board[0][number] == symbol
                and board[1][number] == symbol
                and board[2][number] == symbol):
            return True

    if (board[0][0] == symbol
            and board[1][1] == symbol
            and board[2][2] == symbol):
        return True

    if (board[0][2] == symbol
            and board[1][1] == symbol
            and board[2][0] == symbol):
        return True

    return False


def board_is_full():
    """Return True when every square has an X or an O."""
    for row in board:
        for square in row:
            if square == "":
                return False
    return True


def start_new_round():
    """Clear the board and let X start, while keeping the match scores."""
    global board, current_symbol, game_is_over, message

    board = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""],
    ]
    current_symbol = "X"
    game_is_over = False
    message = f"New round! {x_player_name} goes first. Click an empty square."
    mark_drawer.clear()
    draw_board()
    show_game_info()


def handle_mouse_click(x, y):
    """Turn a mouse click into a board move or a new-round click."""
    global current_symbol, game_is_over, message

    # The button is below the board.
    if -110 <= x <= 110 and -285 <= y <= -235:
        start_new_round()
        return

    if game_is_over:
        return

    # Ignore clicks outside the 3 by 3 board.
    if not (BOARD_LEFT <= x < BOARD_LEFT + 3 * CELL_SIZE
            and BOARD_BOTTOM <= y < BOARD_BOTTOM + 3 * CELL_SIZE):
        return

    column = int((x - BOARD_LEFT) / CELL_SIZE)
    row = 2 - int((y - BOARD_BOTTOM) / CELL_SIZE)

    if board[row][column] != "":
        message = "That square is taken. Pick an empty one!"
        show_game_info()
        return

    board[row][column] = current_symbol
    draw_mark(row, column, current_symbol)

    if has_winner(current_symbol):
        if current_symbol == "X":
            scores[0] = scores[0] + 1
        else:
            scores[1] = scores[1] + 1
        game_is_over = True
        if current_symbol == "X":
            winner_name = x_player_name
        else:
            winner_name = o_player_name
        message = f"{winner_name} wins this round! Click NEW ROUND to play again."
    elif board_is_full():
        game_is_over = True
        message = "It's a tie! Click NEW ROUND to play again."
    elif current_symbol == "X":
        current_symbol = "O"
        message = f"{o_player_name}'s turn (O)! Click an empty square."
    else:
        current_symbol = "X"
        message = f"{x_player_name}'s turn (X)! Click an empty square."

    show_game_info()


def connect_mouse():
    """Connect mouse clicks to the game block."""
    screen.onclick(handle_mouse_click)


def finish_game():
    """Keep the game open so players can click the board."""
    screen.mainloop()


# ==========================================
# STUDENT PLAYGROUND
# Change the colors above and take turns clicking squares.
# Write the players' names in x_player_name and o_player_name above.
# First player to make a row of three marks wins the round.
# Try editing draw_x() and draw_o() to create your own mark designs.
# ==========================================
set_up_game()
draw_board()
draw_new_round_button()
show_game_info()
connect_mouse()
finish_game()
