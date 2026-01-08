# Design a GUI application using Tkinter that: 
# Accepts two numbers as input. 
# Displays their sum when a button is clicked. 
# Use Entry, Label, and Button widgets. 
# Add basic input validation (e.g., both fields must be filled). 

import tkinter as tk
from tkinter import messagebox

def add_numbers():
    if entry1.get() == "" or entry2.get() == "":
        messagebox.showerror("Error", "Please enter both numbers")
    else:
        num1 = int(entry1.get())
        num2 = int(entry2.get())
        result_label.config(text="Sum: " + str(num1 + num2))

root = tk.Tk()
root.title("Addition App")

tk.Label(root, text="Enter first number").pack()
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter second number").pack()
entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Add", command=add_numbers).pack()

result_label = tk.Label(root, text="Sum:")
result_label.pack()

root.mainloop()
