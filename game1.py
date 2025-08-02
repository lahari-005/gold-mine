import tkinter as tk
import random

class GoldMine:
    def __init__(self, root, rows=None, cols=None):
        # Generate random rows and columns if not provided
        self.rows = rows if rows else random.randint(4, 8)  # Random rows between 4 and 8
        self.cols = cols if cols else random.randint(4, 8)  # Random columns between 4 and 8
        
        self.gold_grid = [[random.randint(1, 9) for _ in range(self.cols)] for _ in range(self.rows)]
        self.path_grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.max_gold = 0
        self.best_path = []

        self.root = root
        self.root.title("Gold Mine Game")

        # UI Elements
        self.grid_frame = tk.Frame(self.root)
        self.grid_frame.pack(pady=10)
        self.header = tk.Label(self.root, text=f"Click 'Start' to find the max gold path\nRows: {self.rows}, Columns: {self.cols}", font=("Arial", 14))
        self.header.pack(pady=5)

        self.buttons = [[None for _ in range(self.cols)] for _ in range(self.rows)]

        for i in range(self.rows):
            for j in range(self.cols):
                btn = tk.Button(self.grid_frame, text=str(self.gold_grid[i][j]), width=4, height=2, font=("Arial", 12), bg=self.get_button_color(self.gold_grid[i][j]))
                btn.grid(row=i, column=j, padx=2, pady=2)
                self.buttons[i][j] = btn

        self.start_btn = tk.Button(self.root, text="Start", command=self.find_max_gold_path, font=("Arial", 12))
        self.start_btn.pack(pady=5)

        self.reset_btn = tk.Button(self.root, text="Reset", command=self.reset_game, font=("Arial", 12))
        self.reset_btn.pack(pady=5)

    def get_button_color(self, gold_value):
        """Returns a color based on the gold value (color coding)."""
        if gold_value > 7:
            return "pink"
        elif gold_value > 4:
            return "white"
        else:
            return "lightblue"

    def find_max_gold_path(self):
        # Initialize the rightmost column
        for i in range(self.rows):
            self.path_grid[i][self.cols - 1] = self.gold_grid[i][self.cols - 1]

        # Fill the table from right to left
        for j in range(self.cols - 2, -1, -1):
            for i in range(self.rows):
                right = self.path_grid[i][j + 1] if j + 1 < self.cols else 0
                right_up = self.path_grid[i - 1][j + 1] if i > 0 and j + 1 < self.cols else 0
                right_down = self.path_grid[i + 1][j + 1] if i < self.rows - 1 and j + 1 < self.cols else 0

                self.path_grid[i][j] = self.gold_grid[i][j] + max(right, right_up, right_down)

        # Find the best starting point in the first column
        max_gold = -1
        start_row = 0
        for i in range(self.rows):
            if self.path_grid[i][0] > max_gold:
                max_gold = self.path_grid[i][0]
                start_row = i

        self.max_gold = max_gold
        self.trace_path(start_row)

    def trace_path(self, start_row):
        i = start_row
        j = 0
        path = [(i, j)]

        while j < self.cols - 1:
            next_moves = []
            if i > 0:
                next_moves.append((self.path_grid[i - 1][j + 1], i - 1))
            next_moves.append((self.path_grid[i][j + 1], i))
            if i < self.rows - 1:
                next_moves.append((self.path_grid[i + 1][j + 1], i + 1))

            _, i = max(next_moves)
            j += 1
            path.append((i, j))

        self.best_path = path
        self.highlight_path()

    def highlight_path(self):
        # Highlight the best path
        for i, j in self.best_path:
            self.buttons[i][j].config(bg="gold", fg="black", relief=tk.SUNKEN)
        self.header.config(text=f"Max Gold Collected: {self.max_gold}")

    def reset_game(self):
        # Reset the grid to a new random state
        self.gold_grid = [[random.randint(1, 9) for _ in range(self.cols)] for _ in range(self.rows)]
        self.path_grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.max_gold = 0
        self.best_path = []

        for i in range(self.rows):
            for j in range(self.cols):
                self.buttons[i][j].config(text=str(self.gold_grid[i][j]), bg=self.get_button_color(self.gold_grid[i][j]), relief=tk.RAISED)
        
        self.header.config(text=f"Click 'Start' to find the max gold path\nRows: {self.rows}, Columns: {self.cols}")

# Run Game
if __name__ == '__main__':
    root = tk.Tk()
    app = GoldMine(root)
    root.mainloop()