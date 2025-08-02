import tkinter as tk
from tkinter import messagebox
import random

# Constants
GRID_SIZE = 5
NUM_TRAPS = 4
NUM_GOLD = 4

# Cell Class
class Cell:
    def __init__(self):
        self.trap = False
        self.gold = False
        self.warning = False
        self.visited = False
        self.had_gold = False

# Game Class
class GoldMineGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Gold Mine Game")

        self.board = [[Cell() for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.buttons = [[None for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.player_pos = (0, 0)
        self.gold_collected = 0
        self.moves = 0
        self.game_over = False

        self.header = tk.Label(self.root, text=self.header_text(), font=("Arial", 14))
        self.header.pack(pady=5)

        self.game_frame = tk.Frame(self.root)
        self.game_frame.pack()

        self.place_traps_and_gold()
        self.update_warnings()
        self.draw_board()

    def header_text(self):
        return f"Gold Collected: {self.gold_collected} / {NUM_GOLD} | Moves: {self.moves}"

    def place_traps_and_gold(self):
        count = 0
        while count < NUM_TRAPS:
            x, y = random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)
            if (x, y) != (0, 0) and not self.board[x][y].trap:
                self.board[x][y].trap = True
                count += 1

        count = 0
        while count < NUM_GOLD:
            x, y = random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)
            if not self.board[x][y].trap and not self.board[x][y].gold:
                self.board[x][y].gold = True
                self.board[x][y].had_gold = True
                count += 1

    def update_warnings(self):
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.board[i][j].trap:
                    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        ni, nj = i + dx, j + dy
                        if 0 <= ni < GRID_SIZE and 0 <= nj < GRID_SIZE:
                            self.board[ni][nj].warning = True

    def draw_board(self):
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                btn = tk.Button(self.game_frame, text="?", width=4, height=2,
                                command=lambda x=i, y=j: self.on_click(x, y))
                btn.grid(row=i, column=j, padx=2, pady=2)
                self.buttons[i][j] = btn
        self.update_buttons()

    def update_buttons(self, reveal_all=False):
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                cell = self.board[i][j]
                btn = self.buttons[i][j]
                is_player = (i, j) == self.player_pos

                # Reveal condition: visited or reveal_all triggered
                reveal = cell.visited or reveal_all

                if is_player and not self.game_over:
                    btn.config(text="", bg="blue")
                elif reveal:
                    if cell.trap:
                        btn.config(text="", bg="red")
                    elif cell.warning:
                        if cell.had_gold:
                            btn.config(text="G", bg="pink")
                        else:
                            btn.config(text="", bg="black", fg="white")
                    else:
                        if cell.had_gold:
                            btn.config(text="G", bg="yellow")
                        else:
                            btn.config(text="", bg="green")
                else:
                    btn.config(text="?", bg="white")

    def on_click(self, x, y):
        if self.game_over:
            return

        if not self.is_adjacent(x, y):
            messagebox.showinfo("Invalid Move", "Move to adjacent cells only!")
            return

        self.player_pos = (x, y)
        cell = self.board[x][y]

        self.moves += 1
        cell.visited = True

        if cell.trap:
            self.game_over = True
            self.update_buttons(reveal_all=True)
            self.header.config(text=self.header_text())
            messagebox.showinfo("Game Over", f"You stepped on a trap!\nTotal Moves: {self.moves}")
            return

        if cell.gold:
            self.gold_collected += 1
            cell.gold = False
            if self.gold_collected == NUM_GOLD:
                self.game_over = True
                self.update_buttons(reveal_all=True)
                self.header.config(text=self.header_text())
                messagebox.showinfo("You Win!", f"You've collected all the gold!\nTotal Moves: {self.moves}")
                return

        self.header.config(text=self.header_text())
        self.update_buttons()

    def is_adjacent(self, x, y):
        px, py = self.player_pos
        return (abs(px - x) == 1 and py == y) or (abs(py - y) == 1 and px == x)

# Run the Game
if __name__ == '__main__':
    root = tk.Tk()
    game = GoldMineGame(root)
    root.mainloop()