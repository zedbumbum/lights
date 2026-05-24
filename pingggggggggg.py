import tkinter as tk
import random

root = tk.Tk()
root.title('Lights Out')

ROWS = 5
COLS = 5

# Initialize grid and buttons list
grid = [[0] * COLS for _ in range(ROWS)]
buttons = []

def on_click(r, c):
    toggle_cell(r, c)
    toggle_cell(r-1, c)
    toggle_cell(r+1, c)
    toggle_cell(r, c-1)
    toggle_cell(r, c+1)
    check_win()

def make_handler(r, c):
    def handler():
        on_click(r, c)
    return handler

def toggle_cell(r, c):
    if 0 <= r < ROWS and 0 <= c < COLS:
        grid[r][c] = 1 - grid[r][c]  # Toggle between 0 and 1
        colour = "yellow" if grid[r][c] == 1 else 'grey20'
        buttons[r * COLS + c].config(bg=colour)

def check_win():
    for row in grid:
        for cell in row:
             if cell == 1:
                return  # A light is still on, keep playing
    status_label.config(text='You win!')

# --- UI Setup ---

# Create the status label at the top
status_label = tk.Label(root, text='Turn off all the lights!', font=('Arial', 16))
status_label.grid(row=0, column=0, columnspan=COLS, pady=10)

# Create the grid of buttons (Only ONCE)
for r in range(ROWS):
    for c in range(COLS):
        # Shifted row by +1 to make room for the status_label at the top
        btn = tk.Button(root, width=6, height=3, bg='grey20', command=make_handler(r, c))
        btn.grid(row=r + 1, column=c, padx=2, pady=2)
        buttons.append(btn)

# --- Game Controls ---

def shuffle_board(clicks=15):
    # We temporarily disconnect check_win during shuffle so it doesn't trigger early
    for _ in range(clicks):
        r = random.randint(0, ROWS-1)
        c = random.randint(0, COLS-1)
        # Toggle cells manually without calling check_win
        toggle_cell(r, c)
        toggle_cell(r-1, c)
        toggle_cell(r+1, c)
        toggle_cell(r, c-1)
        toggle_cell(r, c+1)

def reset_game():
    global grid
    grid = [[0] * COLS for _ in range(ROWS)]
    for r in range(ROWS):
        for c in range(COLS):
            buttons[r * COLS + c].config(bg='grey20')
    status_label.config(text='Turn off all the lights!')
    shuffle_board(15)

# Create the restart button at the bottom
restart_btn = tk.Button(root, text='New Game', font=('Arial', 12), command=reset_game)
restart_btn.grid(row=ROWS + 2, column=0, columnspan=COLS, pady=10)

# Start the game with an initial shuffle
shuffle_board(15)

root.mainloop()