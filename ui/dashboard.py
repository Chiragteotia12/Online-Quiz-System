import tkinter as tk
from ui.quiz_page import QuizPage


class Dashboard(tk.Tk):
    def __init__(self, username):
        super().__init__()

        self.title("Dashboard")
        self.geometry("900x600")
        self.configure(bg="#1E1E2F")

        tk.Label(
            self,
            text=f"Welcome {username}",
            font=("Arial", 26, "bold"),
            bg="#6C63FF",
            fg="white",
            pady=15
        ).pack(fill="x")

        tk.Label(
            self,
            text="Start Your Quiz",
            font=("Arial", 22),
            bg="#1E1E2F",
            fg="white"
        ).pack(pady=100)

        start_btn = tk.Button(
            self,
            text="Start Quiz",
            font=("Arial", 18, "bold"),
            bg="#4CAF50",
            fg="white",
            width=20,
            command=self.start_quiz
        )
        start_btn.pack()

    def start_quiz(self):
        self.destroy()
        quiz = QuizPage()
        quiz.mainloop()