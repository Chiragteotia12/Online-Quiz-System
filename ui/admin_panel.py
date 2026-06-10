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