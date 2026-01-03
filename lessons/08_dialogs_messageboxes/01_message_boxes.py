"""
Lesson 8: Message Boxes
========================
Using built-in message box dialogs
"""

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Message Boxes")
root.geometry("500x600")

title_label = tk.Label(root, text="Message Box Examples", 
                      font=("Arial", 16, "bold"), pady=20)
title_label.pack()

# ===== INFO, WARNING, ERROR =====
frame1 = tk.LabelFrame(root, text="Simple Message Boxes", padx=20, pady=15)
frame1.pack(padx=20, pady=10, fill=tk.X)

tk.Button(frame1, text="Show Info", width=20, bg="#3498db", fg="white",
         command=lambda: messagebox.showinfo("Information", 
         "This is an information message!")).pack(pady=5)

tk.Button(frame1, text="Show Warning", width=20, bg="#f39c12", fg="white",
         command=lambda: messagebox.showwarning("Warning", 
         "This is a warning message!")).pack(pady=5)

tk.Button(frame1, text="Show Error", width=20, bg="#e74c3c", fg="white",
         command=lambda: messagebox.showerror("Error", 
         "This is an error message!")).pack(pady=5)

# ===== QUESTION DIALOGS =====
frame2 = tk.LabelFrame(root, text="Question Dialogs", padx=20, pady=15)
frame2.pack(padx=20, pady=10, fill=tk.X)

result_label = tk.Label(frame2, text="Click buttons to see results", 
                       font=("Arial", 10), fg="gray")
result_label.pack(pady=5)

def ask_yes_no():
    result = messagebox.askyesno("Question", "Do you want to continue?")
    result_label.config(text=f"Result: {'Yes' if result else 'No'}", 
                       fg="green" if result else "red")

def ask_ok_cancel():
    result = messagebox.askokcancel("Confirm", "Proceed with this action?")
    result_label.config(text=f"Result: {'OK' if result else 'Cancel'}", 
                       fg="green" if result else "red")

def ask_retry_cancel():
    result = messagebox.askretrycancel("Failed", "Operation failed. Retry?")
    result_label.config(text=f"Result: {'Retry' if result else 'Cancel'}", 
                       fg="orange" if result else "red")

def ask_yes_no_cancel():
    result = messagebox.askyesnocancel("Save", "Save changes before closing?")
    if result is True:
        result_label.config(text="Result: Yes", fg="green")
    elif result is False:
        result_label.config(text="Result: No", fg="red")
    else:
        result_label.config(text="Result: Cancel", fg="orange")

tk.Button(frame2, text="Ask Yes/No", width=20,
         command=ask_yes_no).pack(pady=3)

tk.Button(frame2, text="Ask OK/Cancel", width=20,
         command=ask_ok_cancel).pack(pady=3)

tk.Button(frame2, text="Ask Retry/Cancel", width=20,
         command=ask_retry_cancel).pack(pady=3)

tk.Button(frame2, text="Ask Yes/No/Cancel", width=20,
         command=ask_yes_no_cancel).pack(pady=3)

# ===== PRACTICAL EXAMPLES =====
frame3 = tk.LabelFrame(root, text="Practical Examples", padx=20, pady=15)
frame3.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

def confirm_delete():
    if messagebox.askyesno("Confirm Delete", 
                          "Are you sure you want to delete this item?\\n\\nThis action cannot be undone!"):
        messagebox.showinfo("Deleted", "Item deleted successfully!")
    else:
        messagebox.showinfo("Cancelled", "Delete operation cancelled")

def save_warning():
    result = messagebox.askyesnocancel("Unsaved Changes", 
                                      "You have unsaved changes.\\n\\nDo you want to save before closing?")
    if result is True:
        messagebox.showinfo("Saved", "Changes saved successfully!")
    elif result is False:
        messagebox.showinfo("Discarded", "Changes discarded")
    else:
        messagebox.showinfo("Cancelled", "Operation cancelled")

def error_with_details():
    error_msg = "Failed to connect to server"
    details = "Error code: 404\\nServer: example.com\\nTimeout: 30s"
    messagebox.showerror("Connection Error", f"{error_msg}\\n\\n{details}")

tk.Button(frame3, text="Confirm Delete Item", width=25, bg="#e74c3c", 
         fg="white", command=confirm_delete).pack(pady=5)

tk.Button(frame3, text="Save Before Close", width=25, bg="#f39c12", 
         fg="white", command=save_warning).pack(pady=5)

tk.Button(frame3, text="Show Error with Details", width=25, bg="#e74c3c", 
         fg="white", command=error_with_details).pack(pady=5)

# Instructions
tk.Label(root, text="💡 Try each button to see different message box types", 
         font=("Arial", 9, "italic"), fg="gray", pady=10).pack()

root.mainloop()
