"""
Lesson 11.2: Enhanced Widgets
Inheriting from specific widgets to add new functionality
"""

import tkinter as tk
from tkinter import messagebox
import re

# =============================================================================
# EXAMPLE 1: Placeholder Entry
# =============================================================================

class PlaceholderEntry(tk.Entry):
    """Entry widget with placeholder text that disappears when typing"""
    
    def __init__(self, parent, placeholder="Enter text...", placeholder_color='grey', **kwargs):
        super().__init__(parent, **kwargs)
        
        self.placeholder = placeholder
        self.placeholder_color = placeholder_color
        self.default_fg_color = kwargs.get('fg', 'black')
        
        self.has_placeholder = False
        
        # Bind events
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)
        
        # Show placeholder initially
        self._show_placeholder()
    
    def _show_placeholder(self):
        """Show the placeholder text"""
        if not self.get():
            self.has_placeholder = True
            self.insert(0, self.placeholder)
            self.config(fg=self.placeholder_color)
    
    def _hide_placeholder(self):
        """Remove the placeholder text"""
        if self.has_placeholder:
            self.has_placeholder = False
            self.delete(0, tk.END)
            self.config(fg=self.default_fg_color)
    
    def _on_focus_in(self, event):
        """Remove placeholder when focused"""
        self._hide_placeholder()
    
    def _on_focus_out(self, event):
        """Show placeholder when unfocused and empty"""
        self._show_placeholder()
    
    def get(self):
        """Override get() to return empty string if placeholder is shown"""
        if self.has_placeholder:
            return ""
        return super().get()
    
    def clear(self):
        """Clear the entry and show placeholder"""
        super().delete(0, tk.END)
        self._show_placeholder()


# =============================================================================
# EXAMPLE 2: Numeric Entry (Only Numbers)
# =============================================================================

class NumericEntry(tk.Entry):
    """Entry widget that only accepts numeric input"""
    
    def __init__(self, parent, allow_decimal=True, allow_negative=True, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.allow_decimal = allow_decimal
        self.allow_negative = allow_negative
        
        # Register validation command
        vcmd = (self.register(self._validate), '%P', '%d')
        self.config(validate='key', validatecommand=vcmd)
    
    def _validate(self, new_value, action_type):
        """Validate that input is numeric"""
        # Allow empty string
        if new_value == "":
            return True
        
        # Allow negative sign at start
        if self.allow_negative and new_value == "-":
            return True
        
        # Build regex pattern
        if self.allow_decimal:
            # Allow numbers with optional decimal point
            pattern = r'^-?\d*\.?\d*$'
        else:
            # Only integers
            pattern = r'^-?\d*$'
        
        return bool(re.match(pattern, new_value))
    
    def get_value(self):
        """Get the numeric value (returns 0 if empty)"""
        text = self.get()
        if not text or text == "-":
            return 0
        
        if self.allow_decimal:
            return float(text)
        else:
            return int(text)
    
    def set_value(self, value):
        """Set a numeric value"""
        self.delete(0, tk.END)
        self.insert(0, str(value))


# =============================================================================
# EXAMPLE 3: Auto-Uppercase Entry
# =============================================================================

class UppercaseEntry(tk.Entry):
    """Entry widget that automatically converts text to uppercase"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Bind to key release
        self.bind('<KeyRelease>', self._to_uppercase)
    
    def _to_uppercase(self, event):
        """Convert text to uppercase"""
        current = self.get()
        cursor_pos = self.index(tk.INSERT)
        
        self.delete(0, tk.END)
        self.insert(0, current.upper())
        
        # Restore cursor position
        self.icursor(cursor_pos)


# =============================================================================
# EXAMPLE 4: Max Length Entry
# =============================================================================

class MaxLengthEntry(tk.Entry):
    """Entry widget with maximum character limit"""
    
    def __init__(self, parent, max_length=10, show_counter=True, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.max_length = max_length
        self.show_counter = show_counter
        
        # Register validation
        vcmd = (self.register(self._validate), '%P')
        self.config(validate='key', validatecommand=vcmd)
        
        # Optional: show character counter
        if show_counter:
            self.counter_label = tk.Label(
                self.master,
                text=f"0/{max_length}",
                font=('Arial', 8),
                fg='grey'
            )
            self.bind('<KeyRelease>', self._update_counter)
    
    def _validate(self, new_value):
        """Validate that length doesn't exceed max"""
        return len(new_value) <= self.max_length
    
    def _update_counter(self, event):
        """Update the character counter"""
        if hasattr(self, 'counter_label'):
            current_len = len(self.get())
            self.counter_label.config(text=f"{current_len}/{self.max_length}")
            
            # Change color when near limit
            if current_len >= self.max_length * 0.9:
                self.counter_label.config(fg='red')
            elif current_len >= self.max_length * 0.7:
                self.counter_label.config(fg='orange')
            else:
                self.counter_label.config(fg='grey')


# =============================================================================
# EXAMPLE 5: Password Entry with Toggle
# =============================================================================

class PasswordEntry(tk.Frame):
    """Password entry with show/hide toggle"""
    
    def __init__(self, parent, width=20, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.visible = False
        
        # Create entry
        self.entry = tk.Entry(self, show='●', width=width)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Create toggle button
        self.toggle_btn = tk.Button(
            self,
            text="👁",
            width=3,
            command=self._toggle_visibility,
            cursor="hand2"
        )
        self.toggle_btn.pack(side=tk.LEFT, padx=(5, 0))
    
    def _toggle_visibility(self):
        """Toggle password visibility"""
        if self.visible:
            # Hide password
            self.entry.config(show='●')
            self.toggle_btn.config(relief=tk.RAISED)
            self.visible = False
        else:
            # Show password
            self.entry.config(show='')
            self.toggle_btn.config(relief=tk.SUNKEN)
            self.visible = True
    
    def get(self):
        """Get the password"""
        return self.entry.get()
    
    def clear(self):
        """Clear the password"""
        self.entry.delete(0, tk.END)


# =============================================================================
# DEMO APPLICATION
# =============================================================================

def demo_app():
    """Demonstrate all enhanced widgets"""
    root = tk.Tk()
    root.title("Lesson 11.2: Enhanced Widgets")
    root.geometry("550x600")
    root.config(bg='white')
    
    # Main container
    container = tk.Frame(root, bg='white')
    container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
    
    # -------------------------------------------------------------------------
    # Demo 1: Placeholder Entry
    # -------------------------------------------------------------------------
    
    section1 = tk.LabelFrame(
        container,
        text="1. Placeholder Entry",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section1.pack(fill=tk.X, pady=(0, 15))
    
    tk.Label(
        section1,
        text="Click inside to see placeholder disappear:",
        bg='white'
    ).pack(anchor='w', pady=(0, 5))
    
    placeholder_entry = PlaceholderEntry(
        section1,
        placeholder="Enter your email...",
        width=40
    )
    placeholder_entry.pack(fill=tk.X)
    
    # -------------------------------------------------------------------------
    # Demo 2: Numeric Entry
    # -------------------------------------------------------------------------
    
    section2 = tk.LabelFrame(
        container,
        text="2. Numeric Entry (Integers Only)",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section2.pack(fill=tk.X, pady=(0, 15))
    
    tk.Label(
        section2,
        text="Try typing letters - they won't appear:",
        bg='white'
    ).pack(anchor='w', pady=(0, 5))
    
    numeric_entry = NumericEntry(
        section2,
        allow_decimal=False,
        allow_negative=False,
        width=40
    )
    numeric_entry.pack(fill=tk.X)
    
    def show_numeric_value():
        value = numeric_entry.get_value()
        messagebox.showinfo("Value", f"Numeric value: {value}\nType: {type(value)}")
    
    tk.Button(
        section2,
        text="Get Value",
        command=show_numeric_value
    ).pack(pady=(5, 0))
    
    # -------------------------------------------------------------------------
    # Demo 3: Auto-Uppercase Entry
    # -------------------------------------------------------------------------
    
    section3 = tk.LabelFrame(
        container,
        text="3. Auto-Uppercase Entry",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section3.pack(fill=tk.X, pady=(0, 15))
    
    tk.Label(
        section3,
        text="Everything you type becomes UPPERCASE:",
        bg='white'
    ).pack(anchor='w', pady=(0, 5))
    
    uppercase_entry = UppercaseEntry(section3, width=40)
    uppercase_entry.pack(fill=tk.X)
    
    # -------------------------------------------------------------------------
    # Demo 4: Max Length Entry
    # -------------------------------------------------------------------------
    
    section4 = tk.LabelFrame(
        container,
        text="4. Max Length Entry (10 characters)",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section4.pack(fill=tk.X, pady=(0, 15))
    
    tk.Label(
        section4,
        text="You can't type more than 10 characters:",
        bg='white'
    ).pack(anchor='w', pady=(0, 5))
    
    entry_frame = tk.Frame(section4, bg='white')
    entry_frame.pack(fill=tk.X)
    
    maxlen_entry = MaxLengthEntry(
        entry_frame,
        max_length=10,
        show_counter=True,
        width=40
    )
    maxlen_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
    
    maxlen_entry.counter_label.pack(side=tk.LEFT, padx=(10, 0))
    
    # -------------------------------------------------------------------------
    # Demo 5: Password Entry with Toggle
    # -------------------------------------------------------------------------
    
    section5 = tk.LabelFrame(
        container,
        text="5. Password Entry with Show/Hide",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section5.pack(fill=tk.X)
    
    tk.Label(
        section5,
        text="Click the eye icon to show/hide password:",
        bg='white'
    ).pack(anchor='w', pady=(0, 5))
    
    password_entry = PasswordEntry(section5, width=35, bg='white')
    password_entry.pack(fill=tk.X)
    
    def show_password():
        pwd = password_entry.get()
        if pwd:
            messagebox.showinfo("Password", f"Your password is: {pwd}")
        else:
            messagebox.showwarning("Empty", "No password entered!")
    
    tk.Button(
        section5,
        text="Show Password",
        command=show_password
    ).pack(pady=(10, 0))
    
    root.mainloop()


if __name__ == "__main__":
    demo_app()
