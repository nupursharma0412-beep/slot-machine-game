import tkinter as tk
import random

# ---------------- CONFIG ---------------- #
ROWS, COLS = 3, 3
SYMBOLS = ["A", "B", "C", "D"]
SYMBOL_WEIGHTS = [2, 4, 6, 8]
SYMBOL_VALUES = {"A": 10, "B": 6, "C": 4, "D": 2}
JACKPOT_MULTIPLIER = 20

# ---------------- MAIN CLASS ---------------- #
class SlotMachine:
    def __init__(self, root):
        self.root = root
        self.root.title("🎰 Advanced Slot Machine")
        self.balance = 100
        self.bet = 1

        self.grid_labels = []
        self.create_ui()

    def create_ui(self):
        tk.Label(self.root, text="Balance:", font=("Arial", 14)).grid(row=0, column=0)
        self.balance_label = tk.Label(self.root, text=str(self.balance), font=("Arial", 14))
        self.balance_label.grid(row=0, column=1)

        tk.Label(self.root, text="Bet:", font=("Arial", 14)).grid(row=0, column=2)
        self.bet_entry = tk.Entry(self.root)
        self.bet_entry.insert(0, "1")
        self.bet_entry.grid(row=0, column=3)

        # Slot grid
        for r in range(ROWS):
            row = []
            for c in range(COLS):
                lbl = tk.Label(self.root, text="?", font=("Arial", 24), width=4, height=2, relief="ridge")
                lbl.grid(row=r+1, column=c, padx=5, pady=5)
                row.append(lbl)
            self.grid_labels.append(row)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 14))
        self.result_label.grid(row=5, column=0, columnspan=4)

        spin_btn = tk.Button(self.root, text="SPIN 🎰", command=self.animate_spin)
        spin_btn.grid(row=6, column=0, columnspan=4, pady=10)

    def spin_logic(self):
        grid = []
        for _ in range(ROWS):
            row = random.choices(SYMBOLS, weights=SYMBOL_WEIGHTS, k=COLS)
            grid.append(row)
        return grid

    def check_win(self, grid):
        winnings = 0
        jackpot = False

        for row in grid:
            if all(symbol == row[0] for symbol in row):
                winnings += SYMBOL_VALUES[row[0]] * self.bet

        # Jackpot condition (all same grid)
        flat = [s for row in grid for s in row]
        if all(s == flat[0] for s in flat):
            winnings += self.bet * JACKPOT_MULTIPLIER
            jackpot = True

        return winnings, jackpot

    def animate_spin(self):
        try:
            self.bet = int(self.bet_entry.get())
        except:
            self.result_label.config(text="Invalid Bet")
            return

        if self.bet > self.balance:
            self.result_label.config(text="Not enough balance")
            return

        self.balance -= self.bet
        self.update_balance()

        self.spin_animation(10)

    def spin_animation(self, cycles):
        if cycles > 0:
            temp_grid = self.spin_logic()
            self.update_grid(temp_grid)
            self.root.after(100, lambda: self.spin_animation(cycles-1))
        else:
            final_grid = self.spin_logic()
            self.update_grid(final_grid)
            winnings, jackpot = self.check_win(final_grid)
            self.balance += winnings
            self.update_balance()

            if jackpot:
                self.result_label.config(text=f"🔥 JACKPOT! Won {winnings}")
            else:
                self.result_label.config(text=f"Won {winnings}")

    def update_grid(self, grid):
        for r in range(ROWS):
            for c in range(COLS):
                self.grid_labels[r][c].config(text=grid[r][c])

    def update_balance(self):
        self.balance_label.config(text=str(self.balance))


# ---------------- RUN ---------------- #
root = tk.Tk()
app = SlotMachine(root)
root.mainloop()
