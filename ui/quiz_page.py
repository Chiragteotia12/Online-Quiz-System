import tkinter as tk
from tkinter import messagebox
from questions import questions
from ui.result_page import ResultPage


class QuizPage(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Quiz Page")
        self.geometry("1000x650")
        self.configure(bg="#1E1E2F")

        self.q_index = 0
        self.score = 0

        self.question_label = tk.Label(
            self,
            text="",
            font=("Arial", 20, "bold"),
            wraplength=800,
            bg="#1E1E2F",
            fg="white"
        )
        self.question_label.pack(pady=40)

        self.option_var = tk.StringVar()
        self.options = []

        for i in range(4):
            rb = tk.Radiobutton(
                self,
                text="",
                variable=self.option_var,
                value="",
                font=("Arial", 16),
                bg="#1E1E2F",
                fg="white",
                selectcolor="#6C63FF"
            )
            rb.pack(anchor="w", padx=200, pady=10)
            self.options.append(rb)

        next_btn = tk.Button(
            self,
            text="Next",
            font=("Arial", 16, "bold"),
            bg="#4CAF50",
            fg="white",
            width=15,
            command=self.next_question
        )
        next_btn.pack(pady=40)

        self.load_question()

    def load_question(self):
        q = questions[self.q_index]

        self.question_label.config(text=q["question"])
        self.option_var.set(None)

        for i, option in enumerate(q["options"]):
            self.options[i].config(text=option, value=option)

    def next_question(self):
        selected = self.option_var.get()

        if selected == questions[self.q_index]["answer"]:
            self.score += 1

        self.q_index += 1

        if self.q_index < len(questions):
            self.load_question()
        else:
            messagebox.showinfo("Quiz Completed", "Quiz Finished")
            self.destroy()
            result = ResultPage(self.score, len(questions))
            result.mainloop()