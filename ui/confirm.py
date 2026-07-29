import tkinter as tk


def ask_confirmation(score):

    result = {"answer": False}

    root = tk.Tk()

    root.title("Smart GUI Grounder")
    root.geometry("320x140")

    tk.Label(
        root,
        text=f"Confidence: {score}%\nClick anyway?",
        font=("Arial", 12)
    ).pack(pady=15)

    def yes():
        result["answer"] = True
        root.destroy()

    def no():
        root.destroy()

    tk.Button(root, text="Yes", width=10, command=yes).pack(side="left", padx=30, pady=10)
    tk.Button(root, text="No", width=10, command=no).pack(side="right", padx=30, pady=10)

    root.mainloop()

    return result["answer"]