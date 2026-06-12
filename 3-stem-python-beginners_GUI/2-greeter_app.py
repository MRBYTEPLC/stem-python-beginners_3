# Project 2: Interactive Greeter

## Description
#An application that asks for the user's name through a text field and displays a personalized greeting message when a button is pressed.

## What You Will Learn
#* How to accept text input from a user using `Entry`.
#* How to retrieve text from an input field using `.get()`.
#* How to structure widgets cleanly on the screen.
import tkinter as tk

# 1. Create a function to process the input text
def greet_user():
    user_name = entry.get()  # Get the text written inside the Entry widget
    
    # Check if the user actually typed something
    if user_name:
        greeting_label.config(text=f"Hello, {user_name}! Welcome to GUI programming!")
    else:
        greeting_label.config(text="Please, type your name first!")

# 2. Set up the main application window
root = tk.Tk()
root.title("Greeter App")
root.geometry("400x250")

# 3. Create an instructional label
instruction_label = tk.Label(root, text="Enter your name below:", font=("Arial", 12))
instruction_label.pack(pady=10)

# 4. Create an Entry widget (text input field)
entry = tk.Entry(root, font=("Arial", 12), width=25)
entry.pack(pady=10)

# 5. Create a Button to trigger the greeting
greet_button = tk.Button(root, text="Greet Me", command=greet_user, font=("Arial", 10, "bold"))
greet_button.pack(pady=10)

# 6. Create an empty Label that will show the final greeting message
greeting_label = tk.Label(root, text="", font=("Arial", 12, "italic"), fg="green")
greeting_label.pack(pady=20)

# 7. Start the main event loop
root.mainloop()
