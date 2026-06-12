import tkinter as tk
import random

# Dice faces
rolls = [
    "(  ●  )",
    
    "(  ●  )\n(  ●  )",
    
    "(  ●  )\n( ● ● )",
    
    "( ● ● )\n( ● ● )",
    
    "( ● ● )\n(  ●  )\n( ● ● )",
    
    "( ● ● ● )\n( ● ● ● )"
]

def roll_dice():
    i = random.randint(0, 5)

    result_label.config(
        text=f"Dice Number: {i+1}\n\n{rolls[i]}"
    )

# Main Window
root = tk.Tk()
root.title("Dice Roller")
root.geometry("400x350")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="🎲 Dice Roller",
    font=("Arial", 20, "bold")
)
heading.pack(pady=15)

# Roll Button
roll_button = tk.Button(
    root,
    text="Roll Dice",
    font=("Arial", 14),
    command=roll_dice,
    width=15
)
roll_button.pack(pady=10)

# Result Display
result_label = tk.Label(
    root,
    text="Click 'Roll Dice' to start",
    font=("Courier New", 16),
    justify="center"
)
result_label.pack(pady=20)

# Exit Button
exit_button = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12),
    command=root.destroy,
    width=10
)
exit_button.pack(pady=10)

root.mainloop()