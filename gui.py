import tkinter as tk
from tkinter import filedialog

def select_directory():
    directory = filedialog.askdirectory()
    path_entry.delete(0, tk.END)
    path_entry.insert(0, directory)

root = tk.Tk()
root.title("File Integrity Scanner")
root.configure(bg="lightgray")
root.geometry("900x500")

title = tk.Label(
    root,
    text="File Integrity Monitor",
    font=("Arial", 20, "bold"),
)
title.grid(row=0,column=0)

path_entry = tk.Entry(
    root,
    width=50
)
path_entry.grid(row=0,column=0)


browse_button = tk.Button(
    root,
    text="Browse",
    command=select_directory,
    width=13,
    height=2,
    bg="white",
    fg="blue"
)
browse_button.grid(row=5, column=4, padx=10)


scan_button = tk.Button(
    root,
    text="Scan",
    width=13,
    height=2,
    bg="blue",
    fg="white"
)
scan_button.grid(row=0,column=0)

root.mainloop()