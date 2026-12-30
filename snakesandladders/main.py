import tkinter as tk
from tkinter import messagebox
import random

# ==========================================
# 1. MAIN APPLICATION WINDOW
# ==========================================

BOARD_SIZE = 600
CELL_SIZE = BOARD_SIZE // 10

root = tk.Tk()
root.title("Snakes and Ladders")
root.geometry("1100x850")
root.minsize(1000, 750)
root.configure(bg="#F5E6CA")

title = tk.Label(
    root,
    text="🐍 SNAKES & LADDERS 🪜",
    font=("Arial", 26, "bold"),
    bg="#F5E6CA",
    fg="#713B20"
)
title.pack(pady=15)

main_frame = tk.Frame(root, bg="#F5E6CA")
main_frame.pack(fill="both", expand=True, padx=20, pady=10)


# ==========================================
# 2. BOARD CREATION
# ==========================================

board_frame = tk.Frame(
    main_frame,
    bg="white",
    width=BOARD_SIZE,
    height=BOARD_SIZE
)

board_frame.pack(side="left", padx=15)
board_frame.pack_propagate(False)

board_canvas = tk.Canvas(
    board_frame,
    width=BOARD_SIZE,
    height=BOARD_SIZE,
    bg="white",
    highlightthickness=0
)

board_canvas.pack()

colors = [
    "#F6BD60",
    "#84DCC6",
    "#F7A399",
    "#A9DEF9"
]


def draw_board():

    for row in range(10):

        for col in range(10):

            if row % 2 == 0:
                number = (row * 10) + col + 1
            else:
                number = (row * 10) + (10 - col)

            x1 = col * CELL_SIZE
            y1 = BOARD_SIZE - (row + 1) * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            color = colors[(row + col) % len(colors)]

            board_canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="white",
                width=2
            )

            board_canvas.create_text(
                x1 + 10,
                y1 + 10,
                text=str(number),
                anchor="nw",
                font=("Arial", 14, "bold"),
                fill="black"
            )


draw_board()


# ==========================================
# 3. GET BOARD COORDINATES
# ==========================================

def get_position(number):

    row = (number - 1) // 10
    col = (number - 1) % 10

    if row % 2 == 1:
        col = 9 - col

    x = (col + 0.5) * CELL_SIZE
    y = BOARD_SIZE - (row + 0.5) * CELL_SIZE

    return x, y


# ==========================================
# 4. SNAKES AND LADDERS
# ==========================================

ladders = {
    4: 14,
    9: 31,
    20: 38,
    28: 84,
    40: 59,
    63: 81,
    71: 91
}

snakes = {
    17: 7,
    54: 34,
    62: 18,
    64: 60,
    87: 24,
    93: 73,
    95: 75,
    99: 78
}


# ==========================================
# 5. DRAW LADDERS
# ==========================================

def draw_ladder(start, end):

    x1, y1 = get_position(start)
    x2, y2 = get_position(end)

    dx = x2 - x1
    dy = y2 - y1

    length = (dx**2 + dy**2)**0.5

    px = -dy / length
    py = dx / length

    width = 12

    board_canvas.create_line(
        x1 + px * width, y1 + py * width,
        x2 + px * width, y2 + py * width,
        fill="#704214",
        width=5
    )

    board_canvas.create_line(
        x1 - px * width, y1 - py * width,
        x2 - px * width, y2 - py * width,
        fill="#704214",
        width=5
    )

    for i in range(1, 10):

        t = i / 10

        cx = x1 + dx * t
        cy = y1 + dy * t

        board_canvas.create_line(
            cx + px * width, cy + py * width,
            cx - px * width, cy - py * width,
            fill="#B87333",
            width=4
        )


for start, end in ladders.items():
    draw_ladder(start, end)


# ==========================================
# 6. DRAW SNAKES
# ==========================================

def draw_snake(start, end):

    x1, y1 = get_position(start)
    x2, y2 = get_position(end)

    points = [
        x1, y1,
        x1 + 35, y1 - 15,
        (x1 + x2) / 2 - 30, (y1 + y2) / 2 + 20,
        x2 - 25, y2 + 15,
        x2, y2
    ]

    board_canvas.create_line(
        points,
        fill="#164B27",
        width=18,
        smooth=True,
        splinesteps=36,
        capstyle=tk.ROUND
    )

    board_canvas.create_line(
        points,
        fill="#32A852",
        width=12,
        smooth=True,
        splinesteps=36,
        capstyle=tk.ROUND
    )

    # Snake head
    board_canvas.create_oval(
        x1 - 13, y1 - 13,
        x1 + 13, y1 + 13,
        fill="#32A852",
        outline="#164B27",
        width=3
    )

    # Eyes
    board_canvas.create_oval(
        x1 - 7, y1 - 5,
        x1 - 2, y1,
        fill="white"
    )

    board_canvas.create_oval(
        x1 + 2, y1 - 5,
        x1 + 7, y1,
        fill="white"
    )

    # Pupils
    board_canvas.create_oval(
        x1 - 5, y1 - 4,
        x1 - 3, y1 - 2,
        fill="black"
    )

    board_canvas.create_oval(
        x1 + 4, y1 - 4,
        x1 + 6, y1 - 2,
        fill="black"
    )


for start, end in snakes.items():
    draw_snake(start, end)


# ==========================================
# 7. PLAYER VARIABLES
# ==========================================

player1_pos = 0
player2_pos = 0

current_player = 1
game_over = False


# ==========================================
# 8. PLAYER CONTROLS
# ==========================================

control_frame = tk.Frame(
    main_frame,
    bg="#FFF5E6",
    width=300
)

control_frame.pack(
    side="right",
    fill="both",
    expand=True,
    padx=15
)

# Player names
player1_name = "Player 1"
player2_name = "Player 2"

player1_name_var = tk.StringVar(value="Player 1")
player2_name_var = tk.StringVar(value="Player 2")

tk.Label(
    control_frame,
    text="Player 1 Name (Red)",
    font=("Arial", 11, "bold"),
    bg="#FFF5E6",
    fg="red"
).pack(pady=5)

player1_entry = tk.Entry(
    control_frame,
    textvariable=player1_name_var,
    font=("Arial", 12),
    justify="center"
)
player1_entry.pack(pady=5)

tk.Label(
    control_frame,
    text="Player 2 Name (Blue)",
    font=("Arial", 11, "bold"),
    bg="#FFF5E6",
    fg="blue"
).pack(pady=5)

player2_entry = tk.Entry(
    control_frame,
    textvariable=player2_name_var,
    font=("Arial", 12),
    justify="center"
)
player2_entry.pack(pady=5)


# ==========================================
# 9. LIVE PLAYER POSITIONS
# ==========================================

player1_info_label = tk.Label(
    control_frame,
    text="🔴 Player 1: Position 0",
    font=("Arial", 12, "bold"),
    bg="#FFF5E6",
    fg="red"
)
player1_info_label.pack(pady=8)

player2_info_label = tk.Label(
    control_frame,
    text="🔵 Player 2: Position 0",
    font=("Arial", 12, "bold"),
    bg="#FFF5E6",
    fg="blue"
)
player2_info_label.pack(pady=8)


def update_position_labels():

    player1_info_label.config(
        text=f"🔴 {player1_name}: Position {player1_pos}"
    )

    player2_info_label.config(
        text=f"🔵 {player2_name}: Position {player2_pos}"
    )


def apply_player_names():

    global player1_name, player2_name

    player1_name = player1_name_var.get().strip() or "Player 1"
    player2_name = player2_name_var.get().strip() or "Player 2"

    update_position_labels()

    if current_player == 1:
        turn_label.config(
            text=f"🔴 {player1_name}'s Turn"
        )
    else:
        turn_label.config(
            text=f"🔵 {player2_name}'s Turn"
        )


apply_names_button = tk.Button(
    control_frame,
    text="APPLY NAMES",
    font=("Arial", 11, "bold"),
    bg="#84DCC6",
    fg="black",
    command=apply_player_names
)

apply_names_button.pack(pady=10)


# ==========================================
# 10. DICE AND TURN DISPLAY
# ==========================================

dice_button = tk.Button(
    control_frame,
    text="ROLL DICE 🎲",
    font=("Arial", 16, "bold"),
    bg="#F4A261",
    fg="white",
    padx=20,
    pady=10
)

dice_button.pack(pady=20)

dice_label = tk.Label(
    control_frame,
    text="Dice: -",
    font=("Arial", 20, "bold"),
    bg="#FFF5E6"
)

dice_label.pack(pady=10)

turn_label = tk.Label(
    control_frame,
    text="🔴 Player 1's Turn",
    font=("Arial", 16, "bold"),
    bg="#FFF5E6",
    fg="#713B20"
)

turn_label.pack(pady=15)


# ==========================================
# 11. GAME EVENT MESSAGE DISPLAY
# ==========================================

event_label = tk.Label(
    control_frame,
    text="Good luck! Roll the dice to start.",
    font=("Arial", 12, "bold"),
    bg="#FFF5E6",
    fg="#713B20",
    wraplength=260,
    justify="center",
    height=3
)

event_label.pack(pady=10, padx=10, fill="x")


# ==========================================
# 12. DRAW PLAYER TOKENS
# ==========================================

def draw_player_tokens():

    board_canvas.delete("players")

    # Player 1 - Red token
    if player1_pos > 0:

        x1, y1 = get_position(player1_pos)

        board_canvas.create_oval(
            x1 - 23, y1 - 15,
            x1 + 3, y1 + 11,
            fill="red",
            outline="white",
            width=2,
            tags="players"
        )

        board_canvas.create_text(
            x1 - 10, y1 - 2,
            text="1",
            fill="white",
            font=("Arial", 10, "bold"),
            tags="players"
        )

    # Player 2 - Blue token
    if player2_pos > 0:

        x2, y2 = get_position(player2_pos)

        board_canvas.create_oval(
            x2 - 3, y2 - 15,
            x2 + 23, y2 + 11,
            fill="blue",
            outline="white",
            width=2,
            tags="players"
        )

        board_canvas.create_text(
            x2 + 10, y2 - 2,
            text="2",
            fill="white",
            font=("Arial", 10, "bold"),
            tags="players"
        )


# ==========================================
# 13. RESTART GAME
# ==========================================

def restart_game():

    global player1_pos, player2_pos
    global current_player, game_over

    # Reset player positions
    player1_pos = 0
    player2_pos = 0

    # Player 1 starts again
    current_player = 1

    # Reset game status
    game_over = False

    # Reset dice display
    dice_label.config(text="Dice: -")

    # Reset event message
    event_label.config(
        text="New game started! Good luck!",
        font=("Arial", 12, "bold"),
        height=3,
        fg="#713B20"
    )

    # Update position labels
    update_position_labels()

    # Update turn display
    turn_label.config(
        text=f"🔴 {player1_name}'s Turn"
    )

    # Clear old tokens
    draw_player_tokens()

    # Enable dice button
    dice_button.config(state="normal")

    print("\nGame restarted!")


# ==========================================
# PROFESSIONAL RESTART BUTTON - TOP RIGHT
# ==========================================

restart_button = tk.Button(
    root,
    text="↻ Restart",
    font=("Arial", 10, "bold"),
    bg="#34495E",
    fg="white",
    activebackground="#2C3E50",
    activeforeground="white",
    padx=12,
    pady=5,
    relief="flat",
    bd=0,
    cursor="hand2",
    command=restart_game
)

restart_button.place(
    relx=0.975,
    rely=0.105,
    anchor="ne"
)


# ==========================================
# 14. DICE AND GAME LOGIC
# ==========================================

def roll_dice():

    global player1_pos, player2_pos
    global current_player, game_over

    if game_over:
        return

    # Roll the dice
    dice = random.randint(1, 6)

    dice_label.config(text=f"Dice: {dice}")

    # Clear previous event message
    event_label.config(
        text="",
        font=("Arial", 12, "bold"),
        height=3,
        fg="#713B20"
    )

    # Identify current player
    if current_player == 1:

        position = player1_pos
        player_name = player1_name

    else:

        position = player2_pos
        player_name = player2_name

    print(f"\n{player_name} rolled: {dice}")

    # ======================================
    # STARTING CONDITION
    # ======================================

    if position == 0:

        if dice == 6:

            position = 1

            event_label.config(
                text=f"🎉 {player_name} entered the game!",
                fg="#16803C"
            )

            print(f"{player_name} entered the game!")

        else:

            event_label.config(
                text=f"🎲 {player_name} needs a 6 to start!",
                fg="#713B20"
            )

            print(f"{player_name} needs a 6 to start.")

    else:

        new_position = position + dice

        # ==================================
        # EXACT 100 CONDITION
        # ==================================

        if new_position <= 100:

            old_position = position
            position = new_position

            print(f"{player_name} moved to {position}")

            # ==================================
            # CHECK SNAKE
            # ==================================

            if position in snakes:

                snake_start = position
                snake_end = snakes[position]

                position = snake_end

                event_label.config(
                    text=(
                        f"🐍 OOPS!\n\n"
                        f"{player_name} was bitten by a snake!\n\n"
                        f"Your position changed:\n"
                        f"{snake_start}  ➜  {snake_end}"
                    ),
                    font=("Arial", 12, "bold"),
                    wraplength=270,
                    justify="center",
                    height=6,
                    padx=15,
                    pady=15,
                    fg="#D62828"
                )

                print("Oops! Bitten by a snake!")
                print(f"Moved from {snake_start} to {snake_end}")

            # ==================================
            # CHECK LADDER
            # ==================================

            elif position in ladders:

                ladder_start = position
                ladder_end = ladders[position]

                position = ladder_end

                event_label.config(
                    text=(
                        f"🪜 YAHOO! {player_name} "
                        f"climbed a ladder!\n\n"
                        f"Moved from {ladder_start} "
                        f"to {ladder_end}!"
                    ),
                    fg="#16803C"
                )

                print(
                    f"Yahoo! Climbed a ladder! "
                    f"Moved from {ladder_start} to {ladder_end}"
                )

            else:

                event_label.config(
                    text=f"👍 Nice move, {player_name}!",
                    fg="#713B20"
                )

        else:

            event_label.config(
                text=(
                    f"🎲 {player_name}, you need an exact "
                    f"number to reach 100!"
                ),
                fg="#713B20"
            )

            print("You need an exact number to reach 100.")

    # ======================================
    # UPDATE PLAYER POSITION
    # ======================================

    if current_player == 1:

        player1_pos = position

    else:

        player2_pos = position

    # Update live positions
    update_position_labels()

    # Update player tokens
    draw_player_tokens()

    print(f"{player1_name} Position: {player1_pos}")
    print(f"{player2_name} Position: {player2_pos}")

    # ======================================
    # CHECK WINNER
    # ======================================

    if position == 100:

        game_over = True

        event_label.config(
            text=f"🏆 YAHOO! {player_name} WON THE GAME!",
            fg="#16803C"
        )

        turn_label.config(
            text=f"🏆 {player_name} Wins!"
        )

        dice_button.config(state="disabled")

        messagebox.showinfo(
            "Game Over",
            f"🎉 Congratulations {player_name}!\n"
            f"You are the winner!"
        )

        return

    # ======================================
    # SWITCH TURNS
    # ======================================

    if current_player == 1:

        current_player = 2

        turn_label.config(
            text=f"🔵 {player2_name}'s Turn"
        )

    else:

        current_player = 1

        turn_label.config(
            text=f"🔴 {player1_name}'s Turn"
        )


# ==========================================
# 15. CONNECT DICE BUTTON
# ==========================================

dice_button.config(command=roll_dice)


# ==========================================
# 16. INITIAL PLAYER TOKENS
# ==========================================

draw_player_tokens()


# ==========================================
# 17. START APPLICATION
# ==========================================

print("Snakes and Ladders game started!")

root.mainloop()