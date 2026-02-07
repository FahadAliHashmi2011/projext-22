import tkinter as tk
import random

# Game Logic
def play(user_choice):
    options = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(options)
    
    # Determine the winner
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result = "You Win! 🎉"
    else:
        result = "Computer Wins! 🤖"
    
    # Update the display labels
    lbl_choices.config(text=f"You: {user_choice}  |  Computer: {computer_choice}")
    lbl_result.config(text=result)

# GUI Setup
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x300")

# Title Label
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"), pady=20)
title.pack()

# Instruction Label
lbl_instruction = tk.Label(root, text="Choose your move:", font=("Arial", 12))
lbl_instruction.pack(pady=5)

# Button Frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

btn_rock = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock"))
btn_rock.grid(row=0, column=0, padx=5)

btn_paper = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper"))
btn_paper.grid(row=0, column=1, padx=5)

btn_scissors = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors"))
btn_scissors.grid(row=0, column=2, padx=5)

# Results Display
lbl_choices = tk.Label(root, text="Make a move to start!", font=("Arial", 11, "italic"), pady=10)
lbl_choices.pack()

lbl_result = tk.Label(root, text="", font=("Arial", 14, "bold"), fg="blue")
lbl_result.pack()

root.mainloop()
#############################################
import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        # Get values from entry fields
        p = float(entry_principal.get())
        t = float(entry_time.get())
        r = float(entry_rate.get())

        # Simple Interest Calculation
        si = (p * r * t) / 100
        
        # Compound Interest Calculation (Annually)
        amount = p * (pow((1 + r / 100), t))
        ci = amount - p

        # Update result labels
        lbl_si_res.config(text=f"Simple Interest: {si:.2f}")
        lbl_ci_res.config(text=f"Compound Interest: {ci:.2f}")
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numerical values.")

# Main Window Setup
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("350x400")
root.config(padx=20, pady=20)

# Input Labels and Entry Fields
tk.Label(root, text="Principal Amount:", font=("Arial", 10)).pack(pady=5)
entry_principal = tk.Entry(root)
entry_principal.pack()

tk.Label(root, text="Time Period (Years):", font=("Arial", 10)).pack(pady=5)
entry_time = tk.Entry(root)
entry_time.pack()

tk.Label(root, text="Rate of Interest (%):", font=("Arial", 10)).pack(pady=5)
entry_rate = tk.Entry(root)
entry_rate.pack()

# Calculate Button
btn_calc = tk.Button(root, text="Calculate", command=calculate_interest, 
                     bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), pady=5)
btn_calc.pack(pady=20)

# Results Display
lbl_si_res = tk.Label(root, text="Simple Interest: 0.00", font=("Arial", 11, "bold"))
lbl_si_res.pack()

lbl_ci_res = tk.Label(root, text="Compound Interest: 0.00", font=("Arial", 11, "bold"), fg="#2E7D32")
lbl_ci_res.pack(pady=5)

root.mainloop()