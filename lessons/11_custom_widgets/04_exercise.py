"""
Lesson 11 Exercise: Create a Login Form with Custom Widgets
Build a complete login form using custom widgets you've learned
"""

import tkinter as tk
from tkinter import messagebox
import re

# =============================================================================
# TASK: Create these custom widgets and use them to build a login form
# =============================================================================

# TODO 1: Create a LabeledEntry widget (Label + Entry in a Frame)
class LabeledEntry(tk.Frame):
    """A frame with a label above an entry field"""
    
    def __init__(self, parent, label_text, **kwargs):
        super().__init__(parent, **kwargs)
        
        # TODO: Create a label with the given text
        # TODO: Create an entry field
        # TODO: Pack them vertically
        # TODO: Add get(), set(), and clear() methods
        
        pass  # Remove this and write your code


# TODO 2: Create a PasswordEntry widget (Entry with show/hide button)
class PasswordEntry(tk.Frame):
    """Password entry with visibility toggle"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # TODO: Create an entry with show='*'
        # TODO: Create a toggle button with eye icon
        # TODO: Add toggle functionality
        # TODO: Add get() and clear() methods
        
        pass  # Remove this and write your code


# TODO 3: Create an EmailEntry widget (validates email format)
class EmailEntry(tk.Entry):
    """Entry that validates email format"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # TODO: Add email validation on focus out
        # TODO: Change border color if invalid
        # Hint: Use regex pattern: r'^[\w\.-]+@[\w\.-]+\.\w+$'
        
        pass  # Remove this and write your code
    
    def is_valid(self):
        """Check if email is valid"""
        # TODO: Implement email validation
        pass


# TODO 4: Create a RememberMeCheckbox widget (Checkbox with label)
class RememberMeCheckbox(tk.Frame):
    """Checkbox with 'Remember Me' label"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # TODO: Create IntVar for checkbox state
        # TODO: Create Checkbutton
        # TODO: Create label "Remember Me"
        # TODO: Add is_checked() method
        
        pass  # Remove this and write your code


# TODO 5: Create the main LoginForm widget
class LoginForm(tk.Frame):
    """Complete login form using custom widgets"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.config(padx=30, pady=30, relief=tk.RAISED, bd=2)
        
        # TODO: Add title label "Login"
        
        # TODO: Add EmailEntry with label
        
        # TODO: Add PasswordEntry with label
        
        # TODO: Add RememberMeCheckbox
        
        # TODO: Add Login button that calls _on_login
        
        # TODO: Add "Forgot Password?" link (label with click binding)
        
        # TODO: Add "Create Account" link
        
        pass  # Remove this and write your code
    
    def _on_login(self):
        """Handle login button click"""
        # TODO: Get email and password
        # TODO: Validate email
        # TODO: Check if password is not empty
        # TODO: Show success message with email
        # TODO: Show whether "Remember Me" was checked
        
        pass  # Remove this and write your code


# =============================================================================
# SOLUTION (Don't peek until you try!)
# =============================================================================

class LabeledEntrySolution(tk.Frame):
    """A frame with a label above an entry field"""
    
    def __init__(self, parent, label_text, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.label = tk.Label(
            self,
            text=label_text,
            font=('Arial', 10),
            anchor='w'
        )
        self.label.pack(fill=tk.X, pady=(0, 5))
        
        self.entry = tk.Entry(
            self,
            font=('Arial', 11),
            relief=tk.SOLID,
            bd=1
        )
        self.entry.pack(fill=tk.X)
    
    def get(self):
        return self.entry.get()
    
    def set(self, value):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, value)
    
    def clear(self):
        self.entry.delete(0, tk.END)


class PasswordEntrySolution(tk.Frame):
    """Password entry with visibility toggle"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        container = tk.Frame(self)
        container.pack(fill=tk.X)
        
        self.entry = tk.Entry(
            container,
            show='●',
            font=('Arial', 11),
            relief=tk.SOLID,
            bd=1
        )
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.visible = False
        self.toggle_btn = tk.Button(
            container,
            text="👁",
            width=3,
            command=self._toggle,
            cursor='hand2'
        )
        self.toggle_btn.pack(side=tk.LEFT, padx=(5, 0))
    
    def _toggle(self):
        if self.visible:
            self.entry.config(show='●')
            self.toggle_btn.config(relief=tk.RAISED)
        else:
            self.entry.config(show='')
            self.toggle_btn.config(relief=tk.SUNKEN)
        self.visible = not self.visible
    
    def get(self):
        return self.entry.get()
    
    def clear(self):
        self.entry.delete(0, tk.END)


class EmailEntrySolution(tk.Entry):
    """Entry that validates email format"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, font=('Arial', 11), relief=tk.SOLID, bd=1, **kwargs)
        self.bind('<FocusOut>', self._validate)
        self.default_bg = self['bg']
    
    def _validate(self, event):
        if self.is_valid() or not self.get():
            self.config(bg=self.default_bg)
        else:
            self.config(bg='#ffcccc')
    
    def is_valid(self):
        email = self.get()
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return bool(re.match(pattern, email))


class RememberMeCheckboxSolution(tk.Frame):
    """Checkbox with 'Remember Me' label"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.var = tk.IntVar()
        
        self.checkbox = tk.Checkbutton(
            self,
            text="Remember Me",
            variable=self.var,
            font=('Arial', 9)
        )
        self.checkbox.pack(anchor='w')
    
    def is_checked(self):
        return bool(self.var.get())


class LoginFormSolution(tk.Frame):
    """Complete login form using custom widgets"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.config(padx=30, pady=30, relief=tk.RAISED, bd=2, bg='white')
        
        # Title
        title = tk.Label(
            self,
            text="Login",
            font=('Arial', 24, 'bold'),
            bg='white'
        )
        title.pack(pady=(0, 30))
        
        # Email field
        email_label = tk.Label(
            self,
            text="Email Address",
            font=('Arial', 10),
            bg='white',
            anchor='w'
        )
        email_label.pack(fill=tk.X, pady=(0, 5))
        
        self.email_entry = EmailEntrySolution(self)
        self.email_entry.pack(fill=tk.X)
        
        # Password field
        password_label = tk.Label(
            self,
            text="Password",
            font=('Arial', 10),
            bg='white',
            anchor='w'
        )
        password_label.pack(fill=tk.X, pady=(15, 5))
        
        self.password_entry = PasswordEntrySolution(self, bg='white')
        self.password_entry.pack(fill=tk.X)
        
        # Remember me
        self.remember_me = RememberMeCheckboxSolution(self, bg='white')
        self.remember_me.pack(anchor='w', pady=(10, 0))
        
        # Login button
        login_btn = tk.Button(
            self,
            text="Login",
            command=self._on_login,
            bg='#4CAF50',
            fg='white',
            font=('Arial', 12, 'bold'),
            cursor='hand2',
            height=2
        )
        login_btn.pack(fill=tk.X, pady=(20, 10))
        
        # Forgot password link
        forgot_link = tk.Label(
            self,
            text="Forgot Password?",
            fg='#2196F3',
            bg='white',
            cursor='hand2',
            font=('Arial', 9, 'underline')
        )
        forgot_link.pack(pady=(5, 0))
        forgot_link.bind('<Button-1>', lambda e: messagebox.showinfo(
            "Reset", "Password reset link sent to your email!"
        ))
        
        # Create account link
        signup_frame = tk.Frame(self, bg='white')
        signup_frame.pack(pady=(10, 0))
        
        tk.Label(
            signup_frame,
            text="Don't have an account? ",
            bg='white',
            font=('Arial', 9)
        ).pack(side=tk.LEFT)
        
        signup_link = tk.Label(
            signup_frame,
            text="Sign Up",
            fg='#2196F3',
            bg='white',
            cursor='hand2',
            font=('Arial', 9, 'underline')
        )
        signup_link.pack(side=tk.LEFT)
        signup_link.bind('<Button-1>', lambda e: messagebox.showinfo(
            "Sign Up", "Redirecting to registration page..."
        ))
    
    def _on_login(self):
        """Handle login button click"""
        email = self.email_entry.get()
        password = self.password_entry.get()
        remember = self.remember_me.is_checked()
        
        # Validate
        if not email:
            messagebox.showerror("Error", "Please enter your email")
            self.email_entry.focus()
            return
        
        if not self.email_entry.is_valid():
            messagebox.showerror("Error", "Please enter a valid email address")
            self.email_entry.focus()
            return
        
        if not password:
            messagebox.showerror("Error", "Please enter your password")
            self.password_entry.entry.focus()
            return
        
        # Success
        msg = f"Login successful!\n\n"
        msg += f"Email: {email}\n"
        msg += f"Remember Me: {'Yes' if remember else 'No'}"
        
        messagebox.showinfo("Success", msg)
        
        # Clear fields
        self.email_entry.delete(0, tk.END)
        self.password_entry.clear()


# =============================================================================
# DEMO APPLICATION
# =============================================================================

def main():
    """Run the demo - switch between exercise and solution"""
    root = tk.Tk()
    root.title("Lesson 11 Exercise: Login Form")
    root.geometry("450x550")
    root.config(bg='#f0f0f0')
    
    # Instructions
    instructions = tk.Label(
        root,
        text="Complete the custom widgets above to build this login form",
        font=('Arial', 10),
        bg='#f0f0f0',
        pady=10
    )
    instructions.pack()
    
    # Use solution (change to your class names when ready)
    login_form = LoginFormSolution(root, bg='white')
    login_form.pack(pady=20)
    
    # Hint section
    hint_frame = tk.LabelFrame(
        root,
        text="💡 Hints",
        font=('Arial', 10, 'bold'),
        bg='#fff9e6',
        padx=15,
        pady=10
    )
    hint_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
    
    hints = [
        "1. Each widget should inherit from tk.Frame or tk.Entry",
        "2. Call super().__init__(parent) in __init__",
        "3. Use pack() to arrange child widgets",
        "4. Provide get() and clear() methods for data access",
        "5. Use messagebox for errors and success messages"
    ]
    
    for hint in hints:
        tk.Label(
            hint_frame,
            text=hint,
            bg='#fff9e6',
            font=('Arial', 9),
            anchor='w'
        ).pack(fill=tk.X, pady=2)
    
    root.mainloop()


if __name__ == "__main__":
    main()
