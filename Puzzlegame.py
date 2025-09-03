import tkinter as tk
import random
from tkinter import messagebox

class MemoryPuzzle:
    def __init__(self, root):
        self.root = root
        self.root.title("🃏 Memory Puzzle Game")
        self.root.resizable(False, False)

        # Game settings
        self.rows, self.cols = 4, 4
        self.time_limit = 60   # seconds
        self.cards = []
        self.buttons = {}
        self.flipped = []
        self.time_left = self.time_limit

        # Timer label
        self.timer_label = tk.Label(root, text=f"Time: {self.time_left}", font=("Arial", 14, "bold"), fg="red")
        self.timer_label.grid(row=0, column=0, columnspan=self.cols)

        self.create_board()
        self.update_timer()

    def create_board(self):
        """Create shuffled cards and place buttons"""
        symbols = list("🍎🍊🍋🍉🍇🍓🍒🥝")  # 8 unique emojis
        deck = symbols * 2
        random.shuffle(deck)
        self.cards = deck

        for i in range(self.rows):
            for j in range(self.cols):
                idx = i * self.cols + j
                btn = tk.Button(self.root, text="❓", width=6, height=3,
                                command=lambda idx=idx: self.flip_card(idx))
                btn.grid(row=i+1, column=j)
                self.buttons[idx] = btn

    def flip_card(self, idx):
        """Flip a card when clicked"""
        if len(self.flipped) == 2 or self.buttons[idx]["text"] != "❓":
            return

        self.buttons[idx].config(text=self.cards[idx])
        self.flipped.append(idx)

        if len(self.flipped) == 2:
            self.root.after(700, self.check_match)

    def check_match(self):
        """Check if the two flipped cards match"""
        i1, i2 = self.flipped
        if self.cards[i1] == self.cards[i2]:
            self.buttons[i1].config(state="disabled")
            self.buttons[i2].config(state="disabled")
        else:
            self.buttons[i1].config(text="❓")
            self.buttons[i2].config(text="❓")

        self.flipped = []

        # Check for win
        if all(self.buttons[i]["state"] == "disabled" for i in self.buttons):
            messagebox.showinfo("🎉 You Win!", "You matched all pairs in time!")
            self.root.destroy()

    def update_timer(self):
        """Countdown timer"""
        if self.time_left > 0:
            self.time_left -= 1
            self.timer_label.config(text=f"Time: {self.time_left}")
            self.root.after(1000, self.update_timer)
        else:
            messagebox.showerror("⏰ Time’s Up!", "You ran out of time!")
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryPuzzle(root)
    root.mainloop()
