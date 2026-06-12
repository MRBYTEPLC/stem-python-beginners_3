# Project 1: Clicking Counter

## Description
#A simple graphical interface with a button and a text label. Every time you click the button, the counter increases by 1.

## What You Will Learn
#* How to create a main application window.
#* How to add a text label (`Label`) and a button (`Button`).
#* How to use a function to change text dynamically.
#* How to arrange elements vertically using `.pack()`.

import tkinter as tk

# 1. Create a function that runs when the button is clicked
def increase_counter():
    global count  # Use the global count variable
    count += 1    # Add 1 to the current count
    # Update the label text with the new count value
    label.config(text=f"Button clicked {count} times")

# 2. Set up the main application window
window = tk.Tk()
window.title("My First GUI")  # Set the title bar text
window.geometry("300x200")    # Set window size (width x height)

# 3. Initialize the counter variable
count = 0

# 4. Create a Label widget to display text
label = tk.Label(window, text="Button clicked 0 times", font=("Arial", 14))
label.pack(pady=20)  # Add the label to the window with 20 pixels of vertical padding

# 5. Create a Button widget
# 'command=increase_counter' tells the button to run our function when clicked
button = tk.Button(window, text="Click Me!", command=increase_counter, bg="lightblue")
button.pack(pady=10)  # Add the button to the window with 10 pixels of vertical padding

# 6. Start the GUI event loop (keeps the window open and listening for clicks)
window.mainloop()
