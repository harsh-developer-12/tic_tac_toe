import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)

        self.current_player = "X"
        self.board = [""] * 9
        self.buttons = []

        self.label = tk.Label(
            root,
            text="Player X's turn",
            font=("Arial", 18, "bold"),
            padx=20,
            pady=10,
        )
        self.label.pack()

        frame = tk.Frame(root)
        frame.pack()

        for i in range(9):
            btn = tk.Button(
                frame,
                text="",
                font=("Arial", 24, "bold"),
                width=5,
                height=2,
                bg="#f0f0f0",
                activebackground="#e0e0e0",
                command=lambda idx=i: self.on_click(idx),
            )
            btn.grid(row=i // 3, column=i % 3)
            self.buttons.append(btn)

        reset_btn = tk.Button(
            root,
            text="Restart",
            font=("Arial", 12),
            command=self.reset,
        )
        reset_btn.pack(pady=10)

    def on_click(self, index):
        if self.board[index] != "":
            return

        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player)

        if self.check_winner():
            self.highlight_winner()
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            self.reset()
            return

        if "" not in self.board:
            messagebox.showinfo("Game Over", "It's a tie!")
            self.reset()
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self.label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self):
        win_patterns = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6),
        ]
        for a, b, c in win_patterns:
            if self.board[a] == self.board[b] == self.board[c] != "":
                self.winning_line = (a, b, c)
                return True
        return False

    def highlight_winner(self):
        for index in self.winning_line:
            self.buttons[index].config(bg="#90EE90")

    def reset(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.label.config(text="Player X's turn")
        for btn in self.buttons:
            btn.config(text="", bg="#f0f0f0")


if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
