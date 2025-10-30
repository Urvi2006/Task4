from tkinter import *


def add_task():
    """Add a new task with Edit and Delete buttons."""
    task_text = entry.get().strip() 
    if task_text == "":
        msg_label.config(text="Please type a task!", fg="red")
        return

    msg_label.config(text="")  # clear message

    # new task
    task_frame = Frame(tasks_frame, bg="white", pady=5, padx=5, relief="groove", bd=1)
    task_frame.pack(fill="x", pady=4, padx=10)

    # task-input 
    task_label = Label(task_frame, text=task_text, font=("Arial", 11), bg="white")
    task_label.grid(row=0, column=0, sticky="w")

    # Edit-task
    edit_btn = Button(task_frame, text="Edit", bg="orange", fg="white", width=6,
                      command=lambda: edit_task(task_label, edit_btn))
    edit_btn.grid(row=0, column=1, padx=5)

    # Delete-task
    del_btn = Button(task_frame, text="Delete", bg="red", fg="white", width=6,
                     command=lambda: task_frame.destroy())
    del_btn.grid(row=0, column=2)

    entry.delete(0, END)  # clear entry box


def edit_task(label, edit_button):
    """Enable editing of a task."""
    old_text = label.cget("text")
    label.grid_forget()  # hide the label

    edit_entry = Entry(label.master, font=("Arial", 11), width=25)
    edit_entry.insert(0, old_text)
    edit_entry.grid(row=0, column=0, sticky="w")

    edit_button.config(text="Save", bg="green",
                       command=lambda: save_task(label, edit_entry, edit_button))


def save_task(label, entry_widget, edit_button):
    """Save edited text and restore label."""
    new_text = entry_widget.get().strip()
    if new_text == "":
        msg_label.config(text="Task cannot be empty!", fg="red")
        return
    msg_label.config(text="")
    entry_widget.grid_forget()
    label.config(text=new_text)
    label.grid(row=0, column=0, sticky="w")
    edit_button.config(text="Edit", bg="orange",
                       command=lambda: edit_task(label, edit_button))


def delete_all_tasks():
    """Delete all tasks from the list."""
    for widget in tasks_frame.winfo_children():  # loop through all task frames
        widget.destroy()
    msg_label.config(text="All tasks deleted!", fg="red")



root = Tk()
root.title("My To-Do List")
root.geometry("360x500")
root.config(bg="#f2f2f2")

# heading
Label(root, text=" My To-Do List", font=("Arial", 16, "bold"),
      bg="#f2f2f2", fg="blue").pack(pady=10)

 
entry_frame = Frame(root, bg="#f2f2f2")
entry_frame.pack(pady=10)

entry = Entry(entry_frame, width=25, font=("Arial", 12))
entry.grid(row=0, column=0, padx=5)

add_btn = Button(entry_frame, text="Add", bg="green", fg="white",
                 font=("Arial", 10, "bold"), command=add_task)
add_btn.grid(row=0, column=1, padx=5)

msg_label = Label(root, text="", font=("Arial", 10), bg="#f2f2f2")
msg_label.pack()

tasks_frame = Frame(root, bg="#f2f2f2")
tasks_frame.pack(fill="both", expand=True)

delete_all_btn = Button(root, text="Delete All", bg="red", fg="white",
                        font=("Arial", 11, "bold"), width=15, command=delete_all_tasks)
delete_all_btn.pack(pady=10)

root.mainloop()
