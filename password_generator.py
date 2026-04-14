import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    char_pool = ""
    if use_upper:
        char_pool += string.ascii_uppercase
    if use_lower:
        char_pool += string.ascii_lowercase
    if use_digits:
        char_pool += string.digits
    if use_symbols:
        char_pool += string.punctuation
    if not char_pool:
        return None
    guaranteed = []
    if use_upper:
        guaranteed.append(random.choice(string.ascii_uppercase))
    if use_lower:
        guaranteed.append(random.choice(string.ascii_lowercase))
    if use_digits:
        guaranteed.append(random.choice(string.digits))
    if use_symbols:
        guaranteed.append(random.choice(string.punctuation))
    remaining = [random.choice(char_pool) for _ in range(length - len(guaranteed))]
    all_chars = guaranteed + remaining
    random.shuffle(all_chars)
    return "".join(all_chars)

def on_generate():
    pwd = generate_password(
        length=length_var.get(),
        use_upper=upper_var.get(),
        use_lower=lower_var.get(),
        use_digits=digit_var.get(),
        use_symbols=symbol_var.get(),
    )
    if pwd is None:
        messagebox.showwarning("Oops!", "Kam se kam ek option select karo!")
        return
    password_var.set(pwd)
    history_box.insert(0, pwd)
    if history_box.size() > 5:
        history_box.delete(5)

def copy_password():
    pwd = password_var.get()
    if not pwd:
        messagebox.showinfo("Empty", "Pehle password generate karo!")
        return
    root.clipboard_clear()
    root.clipboard_append(pwd)
    messagebox.showinfo("Copied!", "Password copy ho gaya!")

root = tk.Tk()
root.title("Password Generator")
root.geometry("400x500")
root.configure(bg="#1a1a2e")

length_var = tk.IntVar(value=12)
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digit_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=False)
password_var = tk.StringVar()

tk.Label(root, text="Password Generator",
         font=("Courier New", 18, "bold"),
         bg="#1a1a2e", fg="#e94560").pack(pady=20)

tk.Label(root, text="Length:",
         font=("Courier New", 11),
         bg="#1a1a2e", fg="white").pack()

tk.Scale(root, from_=6, to=32,
         orient="horizontal",
         variable=length_var,
         bg="#1a1a2e", fg="white",
         troughcolor="#0f3460").pack(fill="x", padx=30)

for text, var in [("Uppercase (A-Z)", upper_var),
                   ("Lowercase (a-z)", lower_var),
                   ("Numbers (0-9)", digit_var),
                   ("Symbols (!@#$)", symbol_var)]:
    tk.Checkbutton(root, text=text, variable=var,
                   bg="#1a1a2e", fg="white",
                   selectcolor="#0f3460",
                   font=("Courier New", 10)).pack(anchor="w", padx=30)

tk.Button(root, text="Generate Password",
          command=on_generate,
          bg="#e94560", fg="white",
          font=("Courier New", 12, "bold"),
          relief="flat").pack(pady=15, padx=30, fill="x")

tk.Entry(root, textvariable=password_var,
         font=("Courier New", 12),
         bg="#0f3460", fg="#e94560",
         relief="flat").pack(padx=30, fill="x")

tk.Button(root, text="Copy Password",
          command=copy_password,
          bg="#0f3460", fg="white",
          font=("Courier New", 10),
          relief="flat").pack(pady=8, padx=30, fill="x")

tk.Label(root, text="Recent Passwords:",
         font=("Courier New", 9),
         bg="#1a1a2e", fg="gray").pack()

history_box = tk.Listbox(root,
                          font=("Courier New", 9),
                          bg="#16213e", fg="gray",
                          relief="flat", height=5)
history_box.pack(padx=30, fill="x")

root.mainloop()