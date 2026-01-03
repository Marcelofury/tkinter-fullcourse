"""
Lesson 11.3: Composite Widgets
Complex widgets combining multiple components
"""

import tkinter as tk
from tkinter import ttk, colorchooser, messagebox
from datetime import datetime

# =============================================================================
# EXAMPLE 1: Search Bar with Clear Button
# =============================================================================

class SearchBar(tk.Frame):
    """Search bar with search icon, entry, and clear button"""
    
    def __init__(self, parent, on_search=None, placeholder="Search...", **kwargs):
        super().__init__(parent, **kwargs)
        
        self.on_search = on_search
        
        # Configure frame
        self.config(relief=tk.SOLID, bd=1, bg='white')
        
        # Search icon
        self.search_icon = tk.Label(
            self,
            text="🔍",
            bg='white',
            font=('Arial', 14)
        )
        self.search_icon.pack(side=tk.LEFT, padx=(5, 0))
        
        # Entry field
        self.entry = tk.Entry(
            self,
            bd=0,
            bg='white',
            font=('Arial', 11)
        )
        self.entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        self.entry.insert(0, placeholder)
        self.entry.config(fg='grey')
        
        # Placeholder behavior
        self.placeholder = placeholder
        self.has_placeholder = True
        self.entry.bind('<FocusIn>', self._on_focus_in)
        self.entry.bind('<FocusOut>', self._on_focus_out)
        self.entry.bind('<Return>', self._on_search)
        
        # Clear button
        self.clear_btn = tk.Button(
            self,
            text="✕",
            bd=0,
            bg='white',
            fg='grey',
            font=('Arial', 12),
            cursor='hand2',
            command=self.clear
        )
        self.clear_btn.pack(side=tk.LEFT, padx=(0, 5))
    
    def _on_focus_in(self, event):
        if self.has_placeholder:
            self.entry.delete(0, tk.END)
            self.entry.config(fg='black')
            self.has_placeholder = False
    
    def _on_focus_out(self, event):
        if not self.entry.get():
            self.entry.insert(0, self.placeholder)
            self.entry.config(fg='grey')
            self.has_placeholder = True
    
    def _on_search(self, event):
        text = self.get()
        if self.on_search and text:
            self.on_search(text)
    
    def get(self):
        """Get search text"""
        if self.has_placeholder:
            return ""
        return self.entry.get()
    
    def clear(self):
        """Clear the search"""
        self.entry.delete(0, tk.END)
        self.entry.insert(0, self.placeholder)
        self.entry.config(fg='grey')
        self.has_placeholder = True
        self.entry.focus()


# =============================================================================
# EXAMPLE 2: Color Picker Button
# =============================================================================

class ColorPickerButton(tk.Frame):
    """Button that displays current color and opens color picker"""
    
    def __init__(self, parent, initial_color='#FFFFFF', on_color_change=None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.current_color = initial_color
        self.on_color_change = on_color_change
        
        # Color display
        self.color_display = tk.Label(
            self,
            bg=self.current_color,
            width=3,
            relief=tk.SOLID,
            bd=1
        )
        self.color_display.pack(side=tk.LEFT)
        
        # Color value label
        self.color_label = tk.Label(
            self,
            text=self.current_color,
            font=('Courier', 10),
            width=10
        )
        self.color_label.pack(side=tk.LEFT, padx=5)
        
        # Choose button
        self.choose_btn = tk.Button(
            self,
            text="Choose Color",
            command=self._choose_color,
            cursor='hand2'
        )
        self.choose_btn.pack(side=tk.LEFT)
    
    def _choose_color(self):
        """Open color picker dialog"""
        color = colorchooser.askcolor(
            color=self.current_color,
            title="Choose a color"
        )
        
        if color[1]:  # If user didn't cancel
            self.set_color(color[1])
            if self.on_color_change:
                self.on_color_change(color[1])
    
    def set_color(self, color):
        """Set the current color"""
        self.current_color = color
        self.color_display.config(bg=color)
        self.color_label.config(text=color)
    
    def get_color(self):
        """Get the current color"""
        return self.current_color


# =============================================================================
# EXAMPLE 3: Toolbar Button
# =============================================================================

class ToolbarButton(tk.Frame):
    """Toolbar button with icon and label"""
    
    def __init__(self, parent, text, icon, command=None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.config(cursor='hand2')
        
        # Container for hover effect
        self.button_frame = tk.Frame(
            self,
            relief=tk.FLAT,
            bd=1,
            padx=10,
            pady=5
        )
        self.button_frame.pack()
        
        # Icon label
        self.icon_label = tk.Label(
            self.button_frame,
            text=icon,
            font=('Arial', 20)
        )
        self.icon_label.pack()
        
        # Text label
        self.text_label = tk.Label(
            self.button_frame,
            text=text,
            font=('Arial', 9)
        )
        self.text_label.pack()
        
        # Bind click
        self.command = command
        for widget in [self, self.button_frame, self.icon_label, self.text_label]:
            widget.bind('<Button-1>', self._on_click)
            widget.bind('<Enter>', self._on_enter)
            widget.bind('<Leave>', self._on_leave)
    
    def _on_click(self, event):
        if self.command:
            self.command()
    
    def _on_enter(self, event):
        self.button_frame.config(relief=tk.RAISED, bg='#e0e0e0')
    
    def _on_leave(self, event):
        self.button_frame.config(relief=tk.FLAT, bg='SystemButtonFace')


# =============================================================================
# EXAMPLE 4: Status Bar
# =============================================================================

class StatusBar(tk.Frame):
    """Status bar with multiple sections"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, relief=tk.SUNKEN, bd=1, **kwargs)
        
        # Left section (main status)
        self.left_label = tk.Label(
            self,
            text="Ready",
            anchor=tk.W,
            padx=10
        )
        self.left_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Separator
        ttk.Separator(self, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=2)
        
        # Center section (optional info)
        self.center_label = tk.Label(
            self,
            text="",
            anchor=tk.W,
            padx=10,
            width=20
        )
        self.center_label.pack(side=tk.LEFT)
        
        # Separator
        ttk.Separator(self, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=2)
        
        # Right section (time/date)
        self.right_label = tk.Label(
            self,
            text=datetime.now().strftime("%H:%M:%S"),
            anchor=tk.E,
            padx=10,
            width=15
        )
        self.right_label.pack(side=tk.RIGHT)
        
        # Update time every second
        self._update_time()
    
    def set_status(self, text):
        """Set main status text"""
        self.left_label.config(text=text)
    
    def set_info(self, text):
        """Set center info text"""
        self.center_label.config(text=text)
    
    def _update_time(self):
        """Update the time display"""
        self.right_label.config(text=datetime.now().strftime("%H:%M:%S"))
        self.after(1000, self._update_time)


# =============================================================================
# EXAMPLE 5: Slider with Label
# =============================================================================

class LabeledSlider(tk.Frame):
    """Slider with label showing current value"""
    
    def __init__(self, parent, label, from_=0, to=100, initial=50, 
                 on_change=None, unit="", **kwargs):
        super().__init__(parent, **kwargs)
        
        self.on_change = on_change
        self.unit = unit
        
        # Label
        self.label = tk.Label(
            self,
            text=label,
            font=('Arial', 10, 'bold'),
            width=15,
            anchor='w'
        )
        self.label.pack(side=tk.LEFT, padx=(0, 10))
        
        # Slider
        self.slider = ttk.Scale(
            self,
            from_=from_,
            to=to,
            orient=tk.HORIZONTAL,
            command=self._on_slide
        )
        self.slider.set(initial)
        self.slider.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Value label
        self.value_label = tk.Label(
            self,
            text=f"{initial}{unit}",
            font=('Arial', 10),
            width=8
        )
        self.value_label.pack(side=tk.LEFT, padx=(10, 0))
    
    def _on_slide(self, value):
        """Handle slider movement"""
        int_value = int(float(value))
        self.value_label.config(text=f"{int_value}{self.unit}")
        
        if self.on_change:
            self.on_change(int_value)
    
    def get_value(self):
        """Get current slider value"""
        return int(self.slider.get())
    
    def set_value(self, value):
        """Set slider value"""
        self.slider.set(value)


# =============================================================================
# DEMO APPLICATION
# =============================================================================

def demo_app():
    """Demonstrate all composite widgets"""
    root = tk.Tk()
    root.title("Lesson 11.3: Composite Widgets")
    root.geometry("600x650")
    root.config(bg='white')
    
    # Main container
    container = tk.Frame(root, bg='white')
    container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
    
    # -------------------------------------------------------------------------
    # Demo 1: Search Bar
    # -------------------------------------------------------------------------
    
    section1 = tk.LabelFrame(
        container,
        text="1. Search Bar",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section1.pack(fill=tk.X, pady=(0, 15))
    
    def on_search(text):
        messagebox.showinfo("Search", f"Searching for: {text}")
    
    search_bar = SearchBar(section1, on_search=on_search)
    search_bar.pack(fill=tk.X)
    
    # -------------------------------------------------------------------------
    # Demo 2: Color Picker
    # -------------------------------------------------------------------------
    
    section2 = tk.LabelFrame(
        container,
        text="2. Color Picker Button",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section2.pack(fill=tk.X, pady=(0, 15))
    
    def on_color_change(color):
        messagebox.showinfo("Color Selected", f"New color: {color}")
    
    color_picker = ColorPickerButton(
        section2,
        initial_color='#3498db',
        on_color_change=on_color_change,
        bg='white'
    )
    color_picker.pack()
    
    # -------------------------------------------------------------------------
    # Demo 3: Toolbar Buttons
    # -------------------------------------------------------------------------
    
    section3 = tk.LabelFrame(
        container,
        text="3. Toolbar Buttons",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section3.pack(fill=tk.X, pady=(0, 15))
    
    toolbar = tk.Frame(section3, bg='white')
    toolbar.pack()
    
    ToolbarButton(
        toolbar,
        "Save",
        "💾",
        command=lambda: messagebox.showinfo("Action", "Save clicked!")
    ).pack(side=tk.LEFT, padx=5)
    
    ToolbarButton(
        toolbar,
        "Open",
        "📂",
        command=lambda: messagebox.showinfo("Action", "Open clicked!")
    ).pack(side=tk.LEFT, padx=5)
    
    ToolbarButton(
        toolbar,
        "Print",
        "🖨",
        command=lambda: messagebox.showinfo("Action", "Print clicked!")
    ).pack(side=tk.LEFT, padx=5)
    
    ToolbarButton(
        toolbar,
        "Share",
        "📤",
        command=lambda: messagebox.showinfo("Action", "Share clicked!")
    ).pack(side=tk.LEFT, padx=5)
    
    # -------------------------------------------------------------------------
    # Demo 4: Sliders
    # -------------------------------------------------------------------------
    
    section4 = tk.LabelFrame(
        container,
        text="4. Labeled Sliders",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section4.pack(fill=tk.X, pady=(0, 15))
    
    volume_slider = LabeledSlider(
        section4,
        "Volume",
        from_=0,
        to=100,
        initial=70,
        unit="%",
        bg='white'
    )
    volume_slider.pack(fill=tk.X, pady=5)
    
    brightness_slider = LabeledSlider(
        section4,
        "Brightness",
        from_=0,
        to=100,
        initial=50,
        unit="%",
        bg='white'
    )
    brightness_slider.pack(fill=tk.X, pady=5)
    
    temp_slider = LabeledSlider(
        section4,
        "Temperature",
        from_=16,
        to=30,
        initial=22,
        unit="°C",
        bg='white'
    )
    temp_slider.pack(fill=tk.X, pady=5)
    
    def show_slider_values():
        msg = f"Volume: {volume_slider.get_value()}%\n"
        msg += f"Brightness: {brightness_slider.get_value()}%\n"
        msg += f"Temperature: {temp_slider.get_value()}°C"
        messagebox.showinfo("Slider Values", msg)
    
    tk.Button(
        section4,
        text="Get All Values",
        command=show_slider_values
    ).pack(pady=(10, 0))
    
    # -------------------------------------------------------------------------
    # Demo 5: Status Bar
    # -------------------------------------------------------------------------
    
    section5 = tk.LabelFrame(
        container,
        text="5. Status Bar",
        font=('Arial', 11, 'bold'),
        bg='white',
        padx=15,
        pady=10
    )
    section5.pack(fill=tk.X)
    
    status_bar = StatusBar(section5)
    status_bar.pack(fill=tk.X)
    
    # Buttons to update status
    btn_frame = tk.Frame(section5, bg='white')
    btn_frame.pack(pady=(10, 0))
    
    tk.Button(
        btn_frame,
        text="Working...",
        command=lambda: status_bar.set_status("Processing data...")
    ).pack(side=tk.LEFT, padx=5)
    
    tk.Button(
        btn_frame,
        text="Complete",
        command=lambda: status_bar.set_status("Task completed successfully")
    ).pack(side=tk.LEFT, padx=5)
    
    tk.Button(
        btn_frame,
        text="Set Info",
        command=lambda: status_bar.set_info("Line: 42, Col: 15")
    ).pack(side=tk.LEFT, padx=5)
    
    root.mainloop()


if __name__ == "__main__":
    demo_app()
