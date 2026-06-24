import tkinter as tk
import random
from tkinter import messagebox

# Scores
user_score = 0
computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

# Game Logic
def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    result_text = f"You: {user_choice}\nComputer: {computer_choice}\n\n"

    if user_choice == computer_choice:
        result_text += "It's a TIE!"
        result = "tie"

    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Scissors" and computer_choice == "Paper") or \
         (user_choice == "Paper" and computer_choice == "Rock"):

        user_score += 1
        result_text += "You WIN! 🎉"
        result = "win"

    else:
        computer_score += 1
        result_text += "You LOSE! 😢"
        result = "lose"

    result_label.config(text=result_text)
    score_label.config(text=f"Score → You: {user_score} | Computer: {computer_score}")

# Reset Game
def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    result_label.config(text="Game Reset! Start Playing 😊")
    score_label.config(text="Score → You: 0 | Computer: 0")

# GUI Window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x400")

# Title
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Buttons
tk.Button(root, text="Rock 🪨", width=15, command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper 📄", width=15, command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors ✂️", width=15, command=lambda: play("Scissors")).pack(pady=5)

# Result Display
result_label = tk.Label(root, text="Choose an option to start!", font=("Arial", 12))
result_label.pack(pady=20)

# Score Display
score_label = tk.Label(root, text="Score → You: 0 | Computer: 0", font=("Arial", 12, "bold"))
score_label.pack(pady=10)

# Reset Button (Play Again)
tk.Button(root, text="Reset / Play Again", bg="orange", command=reset_game).pack(pady=10)

# Exit Button
tk.Button(root, text="Exit", bg="red", fg="white", command=root.quit).pack(pady=5)

root.mainloop()