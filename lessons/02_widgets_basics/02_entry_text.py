"""
Lesson 2: Entry and Text Widgets
=================================
Getting text input from users
"""

import tkinter as tk

root = tk.Tk()
root.title("Text Input Widgets")
root.geometry("500x400")

# ===== ENTRY WIDGET (Single-line input) =====
tk.Label(root, text="Single-line Entry:", font=("Arial", 12, "bold")).pack(pady=5)

entry1 = tk.Entry(root, width=30, font=("Arial", 11))
entry1.pack(pady=5)
entry1.insert(0, "Type here...")  # Default text

# Entry with password masking
tk.Label(root, text="Password Entry:", font=("Arial", 12, "bold")).pack(pady=5)
entry2 = tk.Entry(root, width=30, show="*", font=("Arial", 11))
entry2.pack(pady=5)

# Button to get entry values
def show_entry_values():
    text = entry1.get()
    password = entry2.get()
    result_label.config(text=f"Text: {text}\nPassword: {password}")
    print(f"Entry value: {text}")
    print(f"Password: {password}")

tk.Button(root, text="Get Entry Values", command=show_entry_values).pack(pady=5)

result_label = tk.Label(root, text="", justify=tk.LEFT)
result_label.pack(pady=5)

# ===== TEXT WIDGET (Multi-line input) =====
tk.Label(root, text="Multi-line Text:", font=("Arial", 12, "bold")).pack(pady=5)

text_widget = tk.Text(
    root,
    height=5,
    width=40,
    font=("Arial", 10),
    wrap=tk.WORD  # Word wrapping
)
text_widget.pack(pady=5)
text_widget.insert("1.0", "You can type multiple lines here...\n")

# Buttons for text widget operations
def get_text():
    content = text_widget.get("1.0", tk.END)
    print(f"Text content:\n{content}")

def clear_text():
    text_widget.delete("1.0", tk.END)

button_frame = tk.Frame(root)
button_frame.pack(pady=5)

tk.Button(button_frame, text="Get Text", command=get_text).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text="Clear Text", command=clear_text).pack(side=tk.LEFT, padx=5)

root.mainloop()
