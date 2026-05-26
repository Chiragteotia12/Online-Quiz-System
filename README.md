# Online Quiz System — Full Project Code

## 1. main.py

```python
from ui.login_page import LoginPage

if __name__ == "__main__":
    app = LoginPage()
    app.mainloop()
```

---

# 2. database.py

```python
import sqlite3


def connect_db():
    conn = sqlite3.connect("quiz.db")
    return conn
```

---

# 3. questions.py

```python
questions = [
    {
        "question": "What is Python?",
        "options": ["Programming Language", "Snake", "Game", "Browser"],
        "answer": "Programming Language"
    },
    {
        "question": "Which keyword is used for function in Python?",
        "options": ["fun", "define", "def", "function"],
        "answer": "def"
    },
    {
        "question": "Which database is used in this project?",
        "options": ["MongoDB", "SQLite", "MySQL", "Firebase"],
        "answer": "SQLite"
    }
]
```

---

# 4. database/create_tables.py

```python
import sqlite3

conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    score INTEGER
)
''')

conn.commit()
conn.close()

print("Tables created successfully")
```

---

# 5. database/insert_questions.py

```python
from questions import questions

for q in questions:
    print(q)
```

---

# 6. utils/timer.py

```python
class QuizTimer:
    def __init__(self, time_left):
        self.time_left = time_left

    def decrease(self):
        if self.time_left > 0:
            self.time_left -= 1

    def get_time(self):
        return self.time_left
```

---

# 7. utils/score_manager.py

```python
class ScoreManager:
    def __init__(self):
        self.score = 0

    def add_score(self):
        self.score += 1

    def get_score(self):
        return self.score
```

---

# 8. utils/validation.py

```python
def validate_login(username, password):
    if username == "" or password == "":
        return False
    return True
```

---

# 9. ui/login_page.py

```python
import tkinter as tk
from tkinter import messagebox
from ui.dashboard import Dashboard
from utils.validation import validate_login


class LoginPage(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Online Quiz System")
        self.geometry("900x600")
        self.configure(bg="#1E1E2F")

        heading = tk.Label(
            self,
            text="ONLINE QUIZ SYSTEM",
            font=("Arial", 28, "bold"),
            bg="#6C63FF",
            fg="white",
            pady=15
        )
        heading.pack(fill="x")

        tk.Label(
            self,
            text="Username",
            font=("Arial", 16),
            bg="#1E1E2F",
            fg="white"
        ).pack(pady=20)

        self.username_entry = tk.Entry(font=("Arial", 16), width=25)
        self.username_entry.pack()

        tk.Label(
            self,
            text="Password",
            font=("Arial", 16),
            bg="#1E1E2F",
            fg="white"
        ).pack(pady=20)

        self.password_entry = tk.Entry(font=("Arial", 16), show="*", width=25)
        self.password_entry.pack()

        login_btn = tk.Button(
            self,
            text="Login",
            font=("Arial", 16, "bold"),
            bg="#4CAF50",
            fg="white",
            width=15,
            command=self.login
        )
        login_btn.pack(pady=30)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if validate_login(username, password):
            self.destroy()
            dashboard = Dashboard(username)
            dashboard.mainloop()
        else:
            messagebox.showerror("Error", "Invalid Input")
```

---

# 10. ui/dashboard.py

```python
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
```

---

# 11. ui/quiz_page.py

```python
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
```

---

# 12. ui/result_page.py

```python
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
```

---

# 13. ui/admin_panel.py

```python
import tkinter as tk


class AdminPanel(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Admin Panel")
        self.geometry("800x500")
        self.configure(bg="#1E1E2F")

        tk.Label(
            self,
            text="ADMIN PANEL",
            font=("Arial", 26, "bold"),
            bg="#6C63FF",
            fg="white",
            pady=15
        ).pack(fill="x")

        tk.Label(
            self,
            text="Add Questions Feature Coming Soon",
            font=("Arial", 18),
            bg="#1E1E2F",
            fg="white"
        ).pack(pady=100)
```

---

# 14. requirements.txt

```text
pillow
```

---

# 15. README.md

````markdown
# Online Quiz System

A modern GUI-based Online Quiz System developed using Python Tkinter and SQLite.

## Features

- User Login
- Multiple Choice Questions
- Modern GUI
- Score Calculation
- Result Page
- Professional Theme

## Technologies Used

- Python
- Tkinter
- SQLite

## How to Run

```bash
python main.py
````

````

---

# How to Run the Project

## Step 1

Create folders exactly as given in the project structure.

## Step 2

Install required library:

```bash
pip install pillow
````

## Step 3

Run database file:

```bash
python database/create_tables.py
```

## Step 4

Run main project:

```bash
python main.py
```

---

# Recommended Future Improvements

* Timer System
* Dark/Light Mode Toggle
* Leaderboard
* Random Questions
* AI Suggestions
* Subject Selection
* Admin Login
* Student Database
* Graph Analysis
