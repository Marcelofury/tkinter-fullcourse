"""
Lesson 14.1: Animations
Smooth animations and movement with Canvas
"""

import tkinter as tk
import math
import random

# =============================================================================
# EXAMPLE 1: Basic Animation - Moving Ball
# =============================================================================

class MovingBall:
    def __init__(self, root):
        self.root = root
        root.title("Example 1: Moving Ball")
        root.geometry("600x400")
        
        self.canvas = tk.Canvas(root, width=600, height=400, bg='lightblue')
        self.canvas.pack()
        
        # Ball properties
        self.x = 50
        self.y = 200
        self.dx = 3  # Speed in x direction
        self.dy = 2  # Speed in y direction
        
        # Create ball
        self.ball = self.canvas.create_oval(
            self.x-20, self.y-20, self.x+20, self.y+20,
            fill='red', outline='darkred', width=2
        )
        
        # Controls
        control_frame = tk.Frame(root)
        control_frame.pack(pady=10)
        
        self.running = True
        tk.Button(control_frame, text="⏸ Pause", command=self.toggle_pause,
                 bg='#e67e22', fg='white', width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="↻ Reset", command=self.reset,
                 bg='#95a5a6', fg='white', width=10).pack(side=tk.LEFT, padx=5)
        
        # Start animation
        self.animate()
    
    def animate(self):
        if self.running:
            # Update position
            self.x += self.dx
            self.y += self.dy
            
            # Bounce off walls
            if self.x <= 20 or self.x >= 580:
                self.dx *= -1
            if self.y <= 20 or self.y >= 380:
                self.dy *= -1
            
            # Update ball position
            self.canvas.coords(self.ball,
                self.x-20, self.y-20, self.x+20, self.y+20)
        
        # Continue animation (60 FPS)
        self.root.after(16, self.animate)
    
    def toggle_pause(self):
        self.running = not self.running
    
    def reset(self):
        self.x = 50
        self.y = 200
        self.dx = 3
        self.dy = 2

# =============================================================================
# EXAMPLE 2: Multiple Animated Objects
# =============================================================================

class MultipleObjects:
    def __init__(self, root):
        self.root = root
        root.title("Example 2: Multiple Animated Objects")
        root.geometry("700x500")
        
        self.canvas = tk.Canvas(root, width=700, height=450, bg='black')
        self.canvas.pack()
        
        # Create multiple balls
        self.balls = []
        colors = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'cyan', 'magenta']
        
        for i in range(8):
            ball = {
                'x': random.randint(50, 650),
                'y': random.randint(50, 400),
                'dx': random.choice([-3, -2, 2, 3]),
                'dy': random.choice([-3, -2, 2, 3]),
                'color': colors[i],
                'id': None
            }
            
            ball['id'] = self.canvas.create_oval(
                ball['x']-15, ball['y']-15,
                ball['x']+15, ball['y']+15,
                fill=ball['color'], outline='white', width=2
            )
            
            self.balls.append(ball)
        
        # Controls
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Add Ball", command=self.add_ball,
                 bg='#27ae60', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Clear All", command=self.clear_all,
                 bg='#e74c3c', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        self.animate()
    
    def animate(self):
        for ball in self.balls:
            # Update position
            ball['x'] += ball['dx']
            ball['y'] += ball['dy']
            
            # Bounce off walls
            if ball['x'] <= 15 or ball['x'] >= 685:
                ball['dx'] *= -1
            if ball['y'] <= 15 or ball['y'] >= 435:
                ball['dy'] *= -1
            
            # Update on canvas
            self.canvas.coords(ball['id'],
                ball['x']-15, ball['y']-15,
                ball['x']+15, ball['y']+15)
        
        self.root.after(16, self.animate)
    
    def add_ball(self):
        colors = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'cyan', 'magenta']
        ball = {
            'x': 350,
            'y': 225,
            'dx': random.choice([-4, -3, -2, 2, 3, 4]),
            'dy': random.choice([-4, -3, -2, 2, 3, 4]),
            'color': random.choice(colors),
            'id': None
        }
        
        ball['id'] = self.canvas.create_oval(
            ball['x']-15, ball['y']-15,
            ball['x']+15, ball['y']+15,
            fill=ball['color'], outline='white', width=2
        )
        
        self.balls.append(ball)
    
    def clear_all(self):
        for ball in self.balls:
            self.canvas.delete(ball['id'])
        self.balls = []

# =============================================================================
# EXAMPLE 3: Circular Motion
# =============================================================================

class CircularMotion:
    def __init__(self, root):
        self.root = root
        root.title("Example 3: Circular Motion")
        root.geometry("600x600")
        
        self.canvas = tk.Canvas(root, width=600, height=550, bg='navy')
        self.canvas.pack()
        
        # Center point
        self.cx = 300
        self.cy = 275
        
        # Draw center
        self.canvas.create_oval(self.cx-5, self.cy-5, self.cx+5, self.cy+5,
                               fill='white')
        
        # Orbiting objects
        self.objects = []
        
        # Planet 1 - close orbit
        self.objects.append({
            'radius': 80,
            'angle': 0,
            'speed': 0.05,
            'size': 15,
            'color': 'yellow',
            'id': self.canvas.create_oval(0, 0, 30, 30, fill='yellow')
        })
        
        # Planet 2 - medium orbit
        self.objects.append({
            'radius': 150,
            'angle': 0,
            'speed': 0.03,
            'size': 20,
            'color': 'cyan',
            'id': self.canvas.create_oval(0, 0, 40, 40, fill='cyan')
        })
        
        # Planet 3 - far orbit
        self.objects.append({
            'radius': 220,
            'angle': 0,
            'speed': 0.02,
            'size': 12,
            'color': 'red',
            'id': self.canvas.create_oval(0, 0, 24, 24, fill='red')
        })
        
        # Info
        tk.Label(root, text="Planets orbiting in circular motion", 
                font=('Arial', 10)).pack()
        
        self.animate()
    
    def animate(self):
        for obj in self.objects:
            # Update angle
            obj['angle'] += obj['speed']
            
            # Calculate position (circular motion)
            x = self.cx + obj['radius'] * math.cos(obj['angle'])
            y = self.cy + obj['radius'] * math.sin(obj['angle'])
            
            # Update position
            self.canvas.coords(obj['id'],
                x - obj['size'], y - obj['size'],
                x + obj['size'], y + obj['size'])
        
        self.root.after(16, self.animate)

# =============================================================================
# EXAMPLE 4: Gravity Simulation
# =============================================================================

class GravitySimulation:
    def __init__(self, root):
        self.root = root
        root.title("Example 4: Gravity Simulation")
        root.geometry("600x500")
        
        self.canvas = tk.Canvas(root, width=600, height=450, bg='lightgray')
        self.canvas.pack()
        
        # Particles
        self.particles = []
        
        # Controls
        control_frame = tk.Frame(root)
        control_frame.pack(pady=10)
        
        tk.Button(control_frame, text="Drop Ball", command=self.drop_ball,
                 bg='#3498db', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Clear", command=self.clear,
                 bg='#95a5a6', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        tk.Label(control_frame, text="Click canvas to drop balls!").pack(side=tk.LEFT, padx=10)
        
        # Click to drop
        self.canvas.bind('<Button-1>', self.on_click)
        
        self.animate()
    
    def drop_ball(self):
        self.create_particle(300, 50)
    
    def on_click(self, event):
        self.create_particle(event.x, event.y)
    
    def create_particle(self, x, y):
        colors = ['red', 'blue', 'green', 'orange', 'purple']
        particle = {
            'x': x,
            'y': y,
            'vy': 0,  # Vertical velocity
            'gravity': 0.5,
            'bounce': 0.7,  # Bounce damping
            'radius': random.randint(10, 20),
            'color': random.choice(colors),
            'id': None
        }
        
        particle['id'] = self.canvas.create_oval(
            x - particle['radius'], y - particle['radius'],
            x + particle['radius'], y + particle['radius'],
            fill=particle['color'], outline='black', width=2
        )
        
        self.particles.append(particle)
    
    def animate(self):
        for particle in self.particles:
            # Apply gravity
            particle['vy'] += particle['gravity']
            particle['y'] += particle['vy']
            
            # Check ground collision
            if particle['y'] + particle['radius'] >= 450:
                particle['y'] = 450 - particle['radius']
                particle['vy'] *= -particle['bounce']
                
                # Stop if barely moving
                if abs(particle['vy']) < 0.5:
                    particle['vy'] = 0
            
            # Update position
            self.canvas.coords(particle['id'],
                particle['x'] - particle['radius'],
                particle['y'] - particle['radius'],
                particle['x'] + particle['radius'],
                particle['y'] + particle['radius'])
        
        self.root.after(16, self.animate)
    
    def clear(self):
        for particle in self.particles:
            self.canvas.delete(particle['id'])
        self.particles = []

# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    root = tk.Tk()
    root.title("Lesson 14.1: Animations")
    root.geometry("500x450")
    root.config(bg='white')
    
    tk.Label(root, text="Animation Examples", font=('Arial', 20, 'bold'), 
             bg='white').pack(pady=30)
    
    def open_example(example_class):
        window = tk.Toplevel(root)
        example_class(window)
    
    examples = [
        ("Moving Ball", MovingBall, "Simple bouncing ball animation"),
        ("Multiple Objects", MultipleObjects, "Many balls moving simultaneously"),
        ("Circular Motion", CircularMotion, "Planets in orbital motion"),
        ("Gravity Simulation", GravitySimulation, "Falling objects with gravity")
    ]
    
    for title, example_class, description in examples:
        frame = tk.Frame(root, bg='white')
        frame.pack(fill=tk.X, padx=40, pady=10)
        
        btn = tk.Button(frame, text=title, 
                       command=lambda cls=example_class: open_example(cls),
                       bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                       cursor='hand2', width=25, anchor='w', pady=8)
        btn.pack(fill=tk.X)
        
        tk.Label(frame, text=description, bg='white', fg='grey', 
                font=('Arial', 9, 'italic')).pack(anchor='w', padx=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()
