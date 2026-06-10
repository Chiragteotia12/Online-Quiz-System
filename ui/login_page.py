import tkinter as tk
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