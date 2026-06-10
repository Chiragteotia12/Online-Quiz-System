import tkinter as tk


class ResultPage(tk.Tk):
    def __init__(self, score, total):
        super().__init__()

        self.title("Result")
        self.geometry("900x600")
        self.configure(bg="#1E1E2F")

        percentage = (score / total) * 100

        tk.Label(
            self,
            text="QUIZ RESULT",
            font=("Arial", 28, "bold"),
            bg="#6C63FF",
            fg="white",
            pady=15
        ).pack(fill="x")

        tk.Label(
            self,
            text=f"Your Score: {score}/{total}",
            font=("Arial", 24, "bold"),
            bg="#1E1E2F",
            fg="white"
        ).pack(pady=100)

        tk.Label(
            self,
            text=f"Percentage: {percentage:.2f}%",
            font=("Arial", 22),
            bg="#1E1E2F",
            fg="white"
        ).pack(pady=20)

        if percentage >= 70:
            msg = "Excellent Performance"
        elif percentage >= 40:
            msg = "Good Job"
        else:
            msg = "Needs Improvement"

        tk.Label(
            self,
            text=msg,
            font=("Arial", 20, "bold"),
            bg="#1E1E2F",
            fg="#4CAF50"
        ).pack(pady=20)