
import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("400x500")
root.configure(bg="#202040")
root.resizable(False, False)

# Game variables
current_player = "X"
board = [""] * 9
buttons = []

# Check winner
def check_winner():
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] != "":
            return True

    return False

# Button click function
def button_click(index):
    global current_player

    if board[index] == "":
        board[index] = current_player
        buttons[index].config(
            text=current_player,
            state="disabled",
            disabledforeground="white"
        )

        if check_winner():
            messagebox.showinfo(
                "Game Over",
                f"Player {current_player} Wins!"
            )
            reset_game()

        elif "" not in board:
            messagebox.showinfo("Game Over", "It's a Draw!")
            reset_game()

        else:
            current_player = "O" if current_player == "X" else "X"
            status.config(text=f"Player {current_player}'s Turn")

# Reset game
def reset_game():
    global board, current_player

    board = [""] * 9
    current_player = "X"

    for button in buttons:
        button.config(text="", state="normal")

    status.config(text="Player X's Turn")

# Heading
title = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 26, "bold"),
    bg="#202040",
    fg="white"
)
title.pack(pady=20)

# Player status
status = tk.Label(
    root,
    text="Player X's Turn",
    font=("Arial", 16, "bold"),
    bg="#202040",
    fg="#FFD700"
)
status.pack(pady=10)

# Game board
frame = tk.Frame(root, bg="#202040")
frame.pack(pady=20)

for i in range(9):
    button = tk.Button(
        frame,
        text="",
        font=("Arial", 25, "bold"),
        width=5,
        height=2,
        bg="#404080",
        fg="white",
        activebackground="#6060A0",
        command=lambda i=i: button_click(i)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=5,
        pady=5
    )

    buttons.append(button)

# Restart button
restart = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 14, "bold"),
    bg="#FF9800",
    fg="white",
    command=reset_game
)
restart.pack(pady=20)

# Start application
root.mainloop()
