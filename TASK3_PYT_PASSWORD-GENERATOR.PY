import tkinter as tk
import random
import string

def generate_password():
    length = int(length_entry.get())

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def clear():
    length_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Password Generator")
root.geometry("400x200")

tk.Label(root, text="Enter Password Length:").pack(pady=5)

length_entry = tk.Entry(root)
length_entry.pack(pady=5)

tk.Button(root, text="Generate Password",
          command=generate_password).pack(pady=10)

tk.Label(root, text="Generated Password:").pack(pady=5)

password_entry = tk.Entry(root, width=40)
password_entry.pack(pady=5)

tk.Button(root, text="Clear",
          command=clear).pack(pady=5)

root.mainloop()