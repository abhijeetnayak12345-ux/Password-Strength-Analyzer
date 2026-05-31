import tkinter as tk
import re

def check_password():
    password = entry.get()
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 20
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 20
    else:
        suggestions.append("Add uppercase letters")

    if re.search(r"[a-z]", password):
        score += 20
    else:
        suggestions.append("Add lowercase letters")

    if re.search(r"\d", password):
        score += 20
    else:
        suggestions.append("Add numbers")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
    else:
        suggestions.append("Add special characters")

    if score < 40:
        strength = "Weak Password"
        color = "red"
    elif score < 80:
        strength = "Medium Password"
        color = "orange"
    else:
        strength = "Strong Password"
        color = "green"

    result.config(
        text=f"{strength}\nScore: {score}/100",
        fg=color
    )

    if suggestions:
        suggestion_label.config(
            text="Suggestions:\n" + "\n".join(suggestions)
        )
    else:
        suggestion_label.config(
            text="Excellent! Your password is secure."
        )

def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
        show_button.config(text="Hide Password")
    else:
        entry.config(show="*")
        show_button.config(text="Show Password")

def clear_fields():
    entry.delete(0, tk.END)
    result.config(text="")
    suggestion_label.config(text="")

root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("550x450")

title = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

entry = tk.Entry(
    root,
    width=35,
    show="*",
    font=("Arial", 12)
)
entry.pack(pady=10)

show_button = tk.Button(
    root,
    text="Show Password",
    command=toggle_password
)
show_button.pack(pady=5)

check_button = tk.Button(
    root,
    text="Check Strength",
    command=check_password,
    width=20
)
check_button.pack(pady=10)

clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    width=20
)
clear_button.pack(pady=5)

result = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)
result.pack(pady=15)

suggestion_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    justify="left"
)
suggestion_label.pack(pady=10)

root.mainloop()