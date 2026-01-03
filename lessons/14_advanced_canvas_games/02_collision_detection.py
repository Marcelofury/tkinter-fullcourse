"""
Lesson 14.2: Collision Detection
Various collision detection methods for games
"""

import tkinter as tk
import math
import random

# =============================================================================
# EXAMPLE 1: Rectangle Collision (AABB)
# =============================================================================

class RectangleCollision:
    def __init__(self, root):
        self.root = root
        root.title("Example 1: Rectangle Collision Detection")
        root.geometry("600x500")
        
        self.canvas = tk.Canvas(root, width=600, height=450, bg='lightblue')
        self.canvas.pack()
        
        # Player (controlled rectangle)
        self.player_x = 275
        self.player_y = 200
        self.player_w = 50
        self.player_h = 50
        
        self.player = self.canvas.create_rectangle(
            self.player_x, self.player_y,
            self.player_x + self.player_w, self.player_y + self.player_h,
            fill='blue', outline='darkblue', width=2
        )
        
        # Obstacles
        self.obstacles = []
        obstacle_positions = [(100, 100), (400, 300), (200, 350), (450, 150)]
        
        for x, y in obstacle_positions:
            obs = self.canvas.create_rectangle(
                x, y, x+60, y+60,
                fill='red', outline='darkred', width=2
            )
            self.obstacles.append((obs, x, y, 60, 60))
        
        # Status label
        self.status = tk.Label(root, text="Use Arrow Keys to Move | Collisions: 0",
                              font=('Arial', 12), bg='white', pady=5)
        self.status.pack()
        
        self.collision_count = 0
        
        # Controls
        root.bind('<Left>', lambda e: self.move_player(-10, 0))
        root.bind('<Right>', lambda e: self.move_player(10, 0))
        root.bind('<Up>', lambda e: self.move_player(0, -10))
        root.bind('<Down>', lambda e: self.move_player(0, 10))
    
    def move_player(self, dx, dy):
        # Update position
        new_x = self.player_x + dx
        new_y = self.player_y + dy
        
        # Keep in bounds
        if 0 <= new_x <= 550 and 0 <= new_y <= 400:
            self.player_x = new_x
            self.player_y = new_y
            
            # Update canvas
            self.canvas.coords(self.player,
                self.player_x, self.player_y,
                self.player_x + self.player_w, self.player_y + self.player_h)
            
            # Check collisions
            self.check_collisions()
    
    def check_collisions(self):
        colliding = False
        
        for obs, ox, oy, ow, oh in self.obstacles:
            # AABB Collision Detection
            if (self.player_x < ox + ow and
                self.player_x + self.player_w > ox and
                self.player_y < oy + oh and
                self.player_y + self.player_h > oy):
                
                # Collision detected
                self.canvas.itemconfig(obs, fill='yellow')
                colliding = True
                self.collision_count += 1
            else:
                self.canvas.itemconfig(obs, fill='red')
        
        # Update player color
        if colliding:
            self.canvas.itemconfig(self.player, fill='orange')
        else:
            self.canvas.itemconfig(self.player, fill='blue')
        
        self.status.config(text=f"Use Arrow Keys to Move | Collisions: {self.collision_count}")

# =============================================================================
# EXAMPLE 2: Circle Collision
# =============================================================================

class CircleCollision:
    def __init__(self, root):
        self.root = root
        root.title("Example 2: Circle Collision Detection")
        root.geometry("600x500")
        
        self.canvas = tk.Canvas(root, width=600, height=450, bg='black')
        self.canvas.pack()
        
        # Create circles
        self.circles = []
        
        for i in range(6):
            circle = {
                'x': random.randint(50, 550),
                'y': random.randint(50, 400),
                'dx': random.choice([-2, -1, 1, 2]),
                'dy': random.choice([-2, -1, 1, 2]),
                'radius': random.randint(20, 40),
                'color': random.choice(['red', 'blue', 'green', 'yellow', 'cyan', 'magenta']),
                'id': None
            }
            
            circle['id'] = self.canvas.create_oval(
                circle['x'] - circle['radius'],
                circle['y'] - circle['radius'],
                circle['x'] + circle['radius'],
                circle['y'] + circle['radius'],
                fill=circle['color'], outline='white', width=2
            )
            
            self.circles.append(circle)
        
        # Info
        tk.Label(root, text="Circles change color when colliding",
                font=('Arial', 11)).pack()
        
        self.animate()
    
    def animate(self):
        # Move all circles
        for circle in self.circles:
            circle['x'] += circle['dx']
            circle['y'] += circle['dy']
            
            # Bounce off walls
            if circle['x'] - circle['radius'] <= 0 or circle['x'] + circle['radius'] >= 600:
                circle['dx'] *= -1
            if circle['y'] - circle['radius'] <= 0 or circle['y'] + circle['radius'] >= 450:
                circle['dy'] *= -1
            
            # Update position
            self.canvas.coords(circle['id'],
                circle['x'] - circle['radius'],
                circle['y'] - circle['radius'],
                circle['x'] + circle['radius'],
                circle['y'] + circle['radius'])
        
        # Check collisions between all circles
        for i, c1 in enumerate(self.circles):
            colliding = False
            
            for j, c2 in enumerate(self.circles):
                if i != j:
                    # Calculate distance between centers
                    dx = c2['x'] - c1['x']
                    dy = c2['y'] - c1['y']
                    distance = math.sqrt(dx*dx + dy*dy)
                    
                    # Check if distance < sum of radii
                    if distance < c1['radius'] + c2['radius']:
                        colliding = True
                        break
            
            # Change color if colliding
            if colliding:
                self.canvas.itemconfig(c1['id'], fill='white')
            else:
                self.canvas.itemconfig(c1['id'], fill=c1['color'])
        
        self.root.after(16, self.animate)

# =============================================================================
# EXAMPLE 3: Point-in-Rectangle Detection
# =============================================================================

class PointInRectangle:
    def __init__(self, root):
        self.root = root
        root.title("Example 3: Point in Rectangle Detection")
        root.geometry("600x500")
        
        self.canvas = tk.Canvas(root, width=600, height=450, bg='lightgray')
        self.canvas.pack()
        
        # Create rectangles
        self.rectangles = [
            {'x': 100, 'y': 100, 'w': 120, 'h': 80, 'color': 'red', 'id': None},
            {'x': 350, 'y': 150, 'w': 100, 'h': 100, 'color': 'blue', 'id': None},
            {'x': 200, 'y': 300, 'w': 150, 'h': 60, 'color': 'green', 'id': None},
        ]
        
        for rect in self.rectangles:
            rect['id'] = self.canvas.create_rectangle(
                rect['x'], rect['y'],
                rect['x'] + rect['w'], rect['y'] + rect['h'],
                fill=rect['color'], outline='black', width=2
            )
        
        # Cursor indicator
        self.cursor = self.canvas.create_oval(0, 0, 10, 10, fill='yellow', outline='orange')
        
        # Info
        self.info = tk.Label(root, text="Move mouse over rectangles",
                            font=('Arial', 11), bg='white', pady=5)
        self.info.pack()
        
        # Bind mouse motion
        self.canvas.bind('<Motion>', self.on_mouse_move)
    
    def on_mouse_move(self, event):
        # Update cursor position
        self.canvas.coords(self.cursor,
            event.x - 5, event.y - 5,
            event.x + 5, event.y + 5)
        
        # Check which rectangle contains the point
        inside = None
        
        for rect in self.rectangles:
            if (rect['x'] <= event.x <= rect['x'] + rect['w'] and
                rect['y'] <= event.y <= rect['y'] + rect['h']):
                
                # Point is inside this rectangle
                self.canvas.itemconfig(rect['id'], fill='yellow', width=4)
                inside = rect['color']
            else:
                self.canvas.itemconfig(rect['id'], fill=rect['color'], width=2)
        
        if inside:
            self.info.config(text=f"Inside {inside} rectangle at ({event.x}, {event.y})")
        else:
            self.info.config(text=f"Outside all rectangles at ({event.x}, {event.y})")

# =============================================================================
# EXAMPLE 4: Line Intersection
# =============================================================================

class LineIntersection:
    def __init__(self, root):
        self.root = root
        root.title("Example 4: Line Intersection Detection")
        root.geometry("600x550")
        
        self.canvas = tk.Canvas(root, width=600, height=450, bg='white')
        self.canvas.pack()
        
        # Fixed lines (walls)
        self.walls = [
            ((100, 100), (500, 100)),  # Top wall
            ((500, 100), (500, 350)),  # Right wall
            ((500, 350), (100, 350)),  # Bottom wall
            ((100, 350), (100, 100)),  # Left wall
            ((200, 200), (400, 300)),  # Diagonal wall
        ]
        
        for (x1, y1), (x2, y2) in self.walls:
            self.canvas.create_line(x1, y1, x2, y2, fill='black', width=3)
        
        # Moving line (laser)
        self.laser_x = 300
        self.laser_y = 225
        self.laser_angle = 0
        self.laser_length = 150
        
        self.laser = self.canvas.create_line(0, 0, 0, 0, fill='red', width=2)
        self.laser_dot = self.canvas.create_oval(0, 0, 10, 10, fill='red')
        
        # Intersection points
        self.intersections = []
        
        # Controls
        control_frame = tk.Frame(root)
        control_frame.pack(pady=10)
        
        tk.Label(control_frame, text="Laser Angle:").pack(side=tk.LEFT)
        
        self.angle_scale = tk.Scale(control_frame, from_=0, to=360,
                                    orient=tk.HORIZONTAL, length=200,
                                    command=self.update_laser)
        self.angle_scale.set(0)
        self.angle_scale.pack(side=tk.LEFT, padx=10)
        
        self.info = tk.Label(root, text="Adjust angle to detect intersections",
                            font=('Arial', 10))
        self.info.pack()
        
        self.update_laser(0)
    
    def update_laser(self, angle):
        angle_rad = math.radians(float(angle))
        
        # Calculate laser endpoint
        end_x = self.laser_x + self.laser_length * math.cos(angle_rad)
        end_y = self.laser_y + self.laser_length * math.sin(angle_rad)
        
        # Update laser line
        self.canvas.coords(self.laser,
            self.laser_x, self.laser_y, end_x, end_y)
        
        # Update laser origin dot
        self.canvas.coords(self.laser_dot,
            self.laser_x - 5, self.laser_y - 5,
            self.laser_x + 5, self.laser_y + 5)
        
        # Clear previous intersections
        for dot in self.intersections:
            self.canvas.delete(dot)
        self.intersections = []
        
        # Check intersections with all walls
        intersection_count = 0
        
        for (wx1, wy1), (wx2, wy2) in self.walls:
            intersection = self.line_intersection(
                self.laser_x, self.laser_y, end_x, end_y,
                wx1, wy1, wx2, wy2
            )
            
            if intersection:
                ix, iy = intersection
                # Draw intersection point
                dot = self.canvas.create_oval(
                    ix - 5, iy - 5, ix + 5, iy + 5,
                    fill='yellow', outline='orange', width=2
                )
                self.intersections.append(dot)
                intersection_count += 1
        
        self.info.config(text=f"Intersections detected: {intersection_count}")
    
    def line_intersection(self, x1, y1, x2, y2, x3, y3, x4, y4):
        """Check if line (x1,y1)-(x2,y2) intersects with (x3,y3)-(x4,y4)"""
        denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        
        if abs(denom) < 1e-10:
            return None  # Parallel lines
        
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / denom
        u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / denom
        
        if 0 <= t <= 1 and 0 <= u <= 1:
            # Intersection point
            ix = x1 + t * (x2 - x1)
            iy = y1 + t * (y2 - y1)
            return (ix, iy)
        
        return None

# =============================================================================
# MAIN MENU
# =============================================================================

def main():
    root = tk.Tk()
    root.title("Lesson 14.2: Collision Detection")
    root.geometry("500x450")
    root.config(bg='white')
    
    tk.Label(root, text="Collision Detection Examples", font=('Arial', 20, 'bold'),
             bg='white').pack(pady=30)
    
    def open_example(example_class):
        window = tk.Toplevel(root)
        example_class(window)
    
    examples = [
        ("Rectangle Collision (AABB)", RectangleCollision, "Axis-Aligned Bounding Box collision"),
        ("Circle Collision", CircleCollision, "Distance-based circle collision"),
        ("Point in Rectangle", PointInRectangle, "Mouse cursor detection"),
        ("Line Intersection", LineIntersection, "Line-to-line collision")
    ]
    
    for title, example_class, description in examples:
        frame = tk.Frame(root, bg='white')
        frame.pack(fill=tk.X, padx=40, pady=10)
        
        btn = tk.Button(frame, text=title,
                       command=lambda cls=example_class: open_example(cls),
                       bg='#e74c3c', fg='white', font=('Arial', 11, 'bold'),
                       cursor='hand2', width=28, anchor='w', pady=8)
        btn.pack(fill=tk.X)
        
        tk.Label(frame, text=description, bg='white', fg='grey',
                font=('Arial', 9, 'italic')).pack(anchor='w', padx=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()
