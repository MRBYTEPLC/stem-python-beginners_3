# Project 3: Background Color Switcher

## Description
#An application featuring multiple buttons. Clicking any button immediately changes the background color of the main window.

## What You Will Learn
#* How to change the background properties of the main window using `.configure()`.
#* How to use lambda expressions to pass specific arguments into button functions.
#* Basic concept of styling widgets.

import tkinter as tk

# 1. Create a function that accepts a color name as an argument
def change_background(color_name):
    # Configure the main window background color property ('bg')
    window.configure(bg=color_name)
    # Update the informational label text to show the current color
    info_label.configure(bg=color_name, text=f"Current color: {color_name.upper()}")

# 2. Set up the main application window
window = tk.Tk()
window.title("Color Switcher")
window.geometry("350x250")
window.configure(bg="white")  # Start with a white background

# 3. Create a label to display the current state
info_label = tk.Label(window, text="Click a button to change color", font=("Arial", 12), bg="white")
info_label.pack(pady=20)

# 4. Create color buttons
# Note: We use 'lambda' so we can pass a specific color string into the function
red_button = tk.Button(window, text="Red", command=lambda: change_background("red"), width=15)
red_button.pack(pady=5)

green_button = tk.Button(window, text="Green", command=lambda: change_background("green"), width=15)
green_button.pack(pady=5)

blue_button = tk.Button(window, text="Blue", command=lambda: change_background("blue"), width=15)
blue_button.pack(pady=5)

# 5. Start the main event loop
window.mainloop()
