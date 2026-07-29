import tkinter as tk


def ask_instruction():

    root = tk.Tk()

    root.title("Smart GUI Grounder")

    root.geometry("400x120")

    result = {"text": ""}

    entry = tk.Entry(
        root,
        font=("Arial", 14)
    )

    entry.pack(
        padx=20,
        pady=20,
        fill="x"
    )

    entry.focus()

    def submit():

        result["text"] = entry.get()

        root.destroy()

    button = tk.Button(
        root,
        text="Run",
        command=submit
    )

    button.pack()

    root.bind("<Return>", lambda e: submit())

    root.mainloop()

    return result["text"]