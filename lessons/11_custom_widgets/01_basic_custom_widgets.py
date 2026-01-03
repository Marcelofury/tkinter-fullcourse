"""
Lesson 11.1: Basic Custom Widgets
Creating simple reusable widgets by inheriting from Frame
"""

import tkinter as tk
from tkinter import messagebox

# =============================================================================
# EXAMPLE 1: Labeled Entry Widget
# =============================================================================

class LabeledEntry(tk.Frame):
    """A frame containing a label and entry widget side by side"""
    
    def __init__(self, parent, label_text, width=20, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Create label
        self.label = tk.Label(
            self,
            text=label_text,
            width=15,
            anchor='w'
        )
        self.label.pack(side=tk.LEFT, padx=(0, 10))
        
        # Create entry
        self.entry = tk.Entry(self, width=width)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
    
    def get(self):
        """Get the current value of the entry"""
        return self.entry.get()
    
    def set(self, value):
        """Set the value of the entry"""
        self.entry.delete(0, tk.END)
        self.entry.insert(0, value)
    
    def clear(self):
        """Clear the entry"""
        self.entry.delete(0, tk.END)
    
    def focus(self):
        """Set focus to the entry"""
        self.entry.focus()


# =============================================================================
# EXAMPLE 2: Counter Widget
# =============================================================================

class Counter(tk.Frame):
    """A counter widget with increment/decrement buttons"""
    
    def __init__(self, parent, initial=0, min_val=0, max_val=100, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.value = initial
        self.min_val = min_val
        self.max_val = max_val
        
        # Decrement button
        self.btn_minus = tk.Button(
            self,
            text="−",
            width=3,
            command=self.decrement,
            font=('Arial', 14, 'bold')
        )
        self.btn_minus.pack(side=tk.LEFT)
        
        # Value display
        self.label_value = tk.Label(
            self,
            text=str(self.value),
            width=8,
            font=('Arial', 14),
            relief=tk.SUNKEN,
            bd=2
        )
        self.label_value.pack(side=tk.LEFT, padx=5)
        
        # Increment button
        self.btn_plus = tk.Button(
            self,
            text="+",
            width=3,
            command=self.increment,
            font=('Arial', 14, 'bold')
        )
        self.btn_plus.pack(side=tk.LEFT)
    
    def increment(self):
        """Increase the counter by 1"""
        if self.value < self.max_val:
            self.value += 1
            self._update_display()
    
    def decrement(self):
        """Decrease the counter by 1"""
        if self.value > self.min_val:
            self.value -= 1
            self._update_display()
    
    def get_value(self):
        """Get the current value"""
        return self.value
    
    def set_value(self, value):
        """Set a specific value"""
        if self.min_val <= value <= self.max_val:
            self.value = value
            self._update_display()
    
    def reset(self):
        """Reset to initial value"""
        self.value = 0
        self._update_display()
    
    def _update_display(self):
        """Private method to update the display"""
        self.label_value.config(text=str(self.value))
        
        # Enable/disable buttons based on limits
        if self.value >= self.max_val:
            self.btn_plus.config(state=tk.DISABLED)
        else:
            self.btn_plus.config(state=tk.NORMAL)
        
        if self.value <= self.min_val:
            self.btn_minus.config(state=tk.DISABLED)
        else:
            self.btn_minus.config(state=tk.NORMAL)


# =============================================================================
# EXAMPLE 3: Star Rating Widget
# =============================================================================

class StarRating(tk.Frame):
    """A star rating widget (1-5 stars)"""
    
    def __init__(self, parent, max_stars=5, initial_rating=0, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.max_stars = max_stars
        self.rating = initial_rating
        self.star_buttons = []
        
        # Create star buttons
        for i in range(max_stars):
            btn = tk.Button(
                self,
                text="☆",  # Empty star
                font=('Arial', 20),
                bd=0,
                bg=self['bg'],
                activebackground=self['bg'],
                command=lambda idx=i: self.set_rating(idx + 1)
            )
            btn.pack(side=tk.LEFT)
            self.star_buttons.append(btn)
            
            # Hover effects
            btn.bind('<Enter>', lambda e, idx=i: self._on_hover(idx))
            btn.bind('<Leave>', lambda e: self._on_leave())
        
        self._update_display()
    
    def set_rating(self, rating):
        """Set the rating (1 to max_stars)"""
        if 0 <= rating <= self.max_stars:
            self.rating = rating
            self._update_display()
    
    def get_rating(self):
        """Get the current rating"""
        return self.rating
    
    def _update_display(self):
        """Update the star display"""
        for i, btn in enumerate(self.star_buttons):
            if i < self.rating:
                btn.config(text="★", fg="gold")  # Filled star
            else:
                btn.config(text="☆", fg="black")  # Empty star
    
    def _on_hover(self, index):
        """Show preview when hovering"""
        for i, btn in enumerate(self.star_buttons):
            if i <= index:
                btn.config(text="★", fg="orange")
            else:
                btn.config(text="☆", fg="black")
    
    def _on_leave(self):
        """Restore actual rating when mouse leaves"""
        self._update_display()


# =============================================================================
# DEMO APPLICATION
# =============================================================================

def demo_app():
    """Demonstrate all custom widgets"""
    root = tk.Tk()
    root.title("Lesson 11.1: Basic Custom Widgets")
    root.geometry("500x450")
    root.config(bg='white')
    
    # Main container
    container = tk.Frame(root, bg='white')
    container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
    
    # -------------------------------------------------------------------------
    # Demo 1: Labeled Entry Widgets
    # -------------------------------------------------------------------------
    
    section1 = tk.LabelFrame(
        container,
        text="1. Labeled Entry Widgets",
        font=('Arial', 12, 'bold'),
        bg='white',
        padx=15,
        pady=15
    )
    section1.pack(fill=tk.X, pady=(0, 20))
    
    # Create multiple labeled entries
    name_field = LabeledEntry(section1, "Full Name:")
    name_field.pack(fill=tk.X, pady=5)
    
    email_field = LabeledEntry(section1, "Email:")
    email_field.pack(fill=tk.X, pady=5)
    
    phone_field = LabeledEntry(section1, "Phone:")
    phone_field.pack(fill=tk.X, pady=5)
    
    def show_form_data():
        data = f"Name: {name_field.get()}\n"
        data += f"Email: {email_field.get()}\n"
        data += f"Phone: {phone_field.get()}"
        messagebox.showinfo("Form Data", data)
    
    btn_submit = tk.Button(
        section1,
        text="Submit Form",
        command=show_form_data,
        bg='#4CAF50',
        fg='white',
        font=('Arial', 10, 'bold')
    )
    btn_submit.pack(pady=(10, 0))
    
    # -------------------------------------------------------------------------
    # Demo 2: Counter Widget
    # -------------------------------------------------------------------------
    
    section2 = tk.LabelFrame(
        container,
        text="2. Counter Widget",
        font=('Arial', 12, 'bold'),
        bg='white',
        padx=15,
        pady=15
    )
    section2.pack(fill=tk.X, pady=(0, 20))
    
    tk.Label(
        section2,
        text="Quantity (0-10):",
        bg='white',
        font=('Arial', 10)
    ).pack(anchor='w')
    
    counter = Counter(section2, initial=1, min_val=0, max_val=10, bg='white')
    counter.pack(pady=10)
    
    def show_counter_value():
        messagebox.showinfo("Counter Value", f"Current value: {counter.get_value()}")
    
    btn_frame = tk.Frame(section2, bg='white')
    btn_frame.pack()
    
    tk.Button(
        btn_frame,
        text="Get Value",
        command=show_counter_value
    ).pack(side=tk.LEFT, padx=5)
    
    tk.Button(
        btn_frame,
        text="Reset",
        command=counter.reset
    ).pack(side=tk.LEFT, padx=5)
    
    # -------------------------------------------------------------------------
    # Demo 3: Star Rating Widget
    # -------------------------------------------------------------------------
    
    section3 = tk.LabelFrame(
        container,
        text="3. Star Rating Widget",
        font=('Arial', 12, 'bold'),
        bg='white',
        padx=15,
        pady=15
    )
    section3.pack(fill=tk.X)
    
    tk.Label(
        section3,
        text="Rate your experience:",
        bg='white',
        font=('Arial', 10)
    ).pack(anchor='w', pady=(0, 10))
    
    rating = StarRating(section3, max_stars=5, initial_rating=0, bg='white')
    rating.pack()
    
    def show_rating():
        stars = rating.get_rating()
        if stars == 0:
            messagebox.showinfo("Rating", "No rating selected")
        else:
            messagebox.showinfo("Rating", f"You rated: {stars} stars!")
    
    tk.Button(
        section3,
        text="Submit Rating",
        command=show_rating,
        bg='#2196F3',
        fg='white',
        font=('Arial', 10, 'bold')
    ).pack(pady=(10, 0))
    
    root.mainloop()


if __name__ == "__main__":
    demo_app()
