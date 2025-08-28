import tkinter as tk
from tkinter import messagebox

def add_task():
    task = task_entry.get()
    if task != "":
        tasks_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def delete_task():
    try:
        selected = tasks_listbox.curselection()
        tasks_listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

def mark_done():
    try:
        selected = tasks_listbox.curselection()
        task = tasks_listbox.get(selected)
        tasks_listbox.delete(selected)
        tasks_listbox.insert(tk.END, task + " ✓")
    except:
        messagebox.showwarning("Warning", "Select a task to mark as done!")

# Main Window
root = tk.Tk()
root.title("To-Do List")

# Input field
task_entry = tk.Entry(root, width=40)
task_entry.pack(pady=10)

# Buttons
add_button = tk.Button(root, text="Add Task", width=15, command=add_task)
add_button.pack()

delete_button = tk.Button(root, text="Delete Task", width=15, command=delete_task)
delete_button.pack()

done_button = tk.Button(root, text="Mark as Done", width=15, command=mark_done)
done_button.pack()

# Listbox
tasks_listbox = tk.Listbox(root, width=50, height=10)
tasks_listbox.pack(pady=10)

root.mainloop()
