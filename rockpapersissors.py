from tkinter import *
from tkinter import ttk
import random

window = Tk()
window.title("Rock Paper Scissors")
window.geometry("400x300")

def play(user):
    computer = random.choice(["Rock", "Paper", "Scissors"])

    if user == computer:
        result = "It's a Draw!"

    elif (user == "Rock" and computer == "Scissors") or \
         (user == "Paper" and computer == "Rock") or \
         (user == "Scissors" and computer == "Paper"):
        result = "You Win!"

    else:
        result = "Computer Wins!"

    lbl1["text"] = "You: " + user
    lbl2["text"] = "Computer: " + computer
    lbl3["text"] = result

ttk.Label(window, text="Choose Rock, Paper or Scissors").pack(pady=10)

ttk.Button(window, text="Rock", command=lambda: play("Rock")).pack()
ttk.Button(window, text="Paper", command=lambda: play("Paper")).pack()
ttk.Button(window, text="Scissors", command=lambda: play("Scissors")).pack()

lbl1 = ttk.Label(window, text="You:")
lbl1.pack(pady=5)

lbl2 = ttk.Label(window, text="Computer:")
lbl2.pack(pady=5)

lbl3 = ttk.Label(window, text="Result:")
lbl3.pack(pady=10)

window.mainloop()