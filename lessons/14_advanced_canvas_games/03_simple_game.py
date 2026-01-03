"""
Lesson 14.3: Simple Game
Complete Breakout/Brick Breaker game
"""

import tkinter as tk
import random

class BreakoutGame:
    def __init__(self, root):
        self.root = root
        root.title("Breakout Game - Use Arrow Keys to Move Paddle")
        root.geometry("600x650")
        root.resizable(False, False)
        
        # Game constants
        self.WIDTH = 600
        self.HEIGHT = 600
        self.PADDLE_WIDTH = 100
        self.PADDLE_HEIGHT = 15
        self.BALL_RADIUS = 8
        self.BRICK_ROWS = 5
        self.BRICK_COLS = 10
        self.BRICK_WIDTH = 58
        self.BRICK_HEIGHT = 20
        
        # Canvas
        self.canvas = tk.Canvas(root, width=self.WIDTH, height=self.HEIGHT, bg='black')
        self.canvas.pack()
        
        # Game state
        self.state = 'MENU'  # MENU, PLAYING, PAUSED, GAME_OVER, WON
        self.score = 0
        self.lives = 3
        self.level = 1
        
        # Paddle
        self.paddle_x = self.WIDTH // 2 - self.PADDLE_WIDTH // 2
        self.paddle_y = self.HEIGHT - 40
        self.paddle_dx = 0
        
        self.paddle = self.canvas.create_rectangle(
            self.paddle_x, self.paddle_y,
            self.paddle_x + self.PADDLE_WIDTH, self.paddle_y + self.PADDLE_HEIGHT,
            fill='white', outline='cyan', width=2
        )
        
        # Ball
        self.ball_x = self.WIDTH // 2
        self.ball_y = self.HEIGHT // 2
        self.ball_dx = 3
        self.ball_dy = -3
        
        self.ball = self.canvas.create_oval(
            self.ball_x - self.BALL_RADIUS, self.ball_y - self.BALL_RADIUS,
            self.ball_x + self.BALL_RADIUS, self.ball_y + self.BALL_RADIUS,
            fill='yellow', outline='orange', width=2
        )
        
        # Bricks
        self.bricks = []
        self.create_bricks()
        
        # UI Elements
        self.score_text = self.canvas.create_text(
            50, 20, text=f"Score: {self.score}", fill='white',
            font=('Arial', 14, 'bold')
        )
        
        self.lives_text = self.canvas.create_text(
            self.WIDTH - 50, 20, text=f"Lives: {self.lives}", fill='white',
            font=('Arial', 14, 'bold')
        )
        
        # Menu text
        self.menu_text = self.canvas.create_text(
            self.WIDTH // 2, self.HEIGHT // 2,
            text="BREAKOUT\n\nPress SPACE to Start\n\nArrow Keys to Move\nP to Pause",
            fill='cyan', font=('Arial', 20, 'bold'), justify='center'
        )
        
        # Controls
        control_frame = tk.Frame(root, bg='black')
        control_frame.pack(fill=tk.X, pady=5)
        
        tk.Button(control_frame, text="New Game", command=self.new_game,
                 bg='#27ae60', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Pause (P)", command=self.toggle_pause,
                 bg='#f39c12', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Quit", command=root.quit,
                 bg='#e74c3c', fg='white', width=12).pack(side=tk.LEFT, padx=5)
        
        # Key bindings
        root.bind('<Left>', lambda e: self.set_paddle_direction(-8))
        root.bind('<Right>', lambda e: self.set_paddle_direction(8))
        root.bind('<KeyRelease-Left>', lambda e: self.set_paddle_direction(0))
        root.bind('<KeyRelease-Right>', lambda e: self.set_paddle_direction(0))
        root.bind('<space>', lambda e: self.start_game())
        root.bind('p', lambda e: self.toggle_pause())
        root.bind('P', lambda e: self.toggle_pause())
        
        # Start game loop
        self.game_loop()
    
    def create_bricks(self):
        """Create brick layout"""
        colors = ['red', 'orange', 'yellow', 'green', 'blue']
        
        for row in range(self.BRICK_ROWS):
            for col in range(self.BRICK_COLS):
                x = col * (self.BRICK_WIDTH + 1) + 5
                y = row * (self.BRICK_HEIGHT + 1) + 50
                
                brick = self.canvas.create_rectangle(
                    x, y, x + self.BRICK_WIDTH, y + self.BRICK_HEIGHT,
                    fill=colors[row], outline='white', width=1
                )
                
                self.bricks.append({
                    'id': brick,
                    'x': x,
                    'y': y,
                    'points': (self.BRICK_ROWS - row) * 10
                })
    
    def set_paddle_direction(self, direction):
        """Set paddle movement direction"""
        if self.state == 'PLAYING':
            self.paddle_dx = direction
    
    def start_game(self):
        """Start the game"""
        if self.state == 'MENU' or self.state == 'GAME_OVER':
            self.state = 'PLAYING'
            self.canvas.itemconfig(self.menu_text, state='hidden')
    
    def toggle_pause(self):
        """Pause/unpause the game"""
        if self.state == 'PLAYING':
            self.state = 'PAUSED'
            self.canvas.itemconfig(self.menu_text, state='normal',
                text="PAUSED\n\nPress P to Continue")
        elif self.state == 'PAUSED':
            self.state = 'PLAYING'
            self.canvas.itemconfig(self.menu_text, state='hidden')
    
    def new_game(self):
        """Reset game"""
        # Reset score and lives
        self.score = 0
        self.lives = 3
        self.state = 'MENU'
        
        # Reset paddle
        self.paddle_x = self.WIDTH // 2 - self.PADDLE_WIDTH // 2
        self.paddle_dx = 0
        
        # Reset ball
        self.ball_x = self.WIDTH // 2
        self.ball_y = self.HEIGHT // 2
        self.ball_dx = 3
        self.ball_dy = -3
        
        # Recreate bricks
        for brick in self.bricks:
            self.canvas.delete(brick['id'])
        self.bricks = []
        self.create_bricks()
        
        # Update UI
        self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
        self.canvas.itemconfig(self.lives_text, text=f"Lives: {self.lives}")
        self.canvas.itemconfig(self.menu_text, state='normal',
            text="BREAKOUT\n\nPress SPACE to Start\n\nArrow Keys to Move\nP to Pause")
    
    def game_loop(self):
        """Main game loop"""
        if self.state == 'PLAYING':
            # Move paddle
            self.paddle_x += self.paddle_dx
            
            # Keep paddle in bounds
            if self.paddle_x < 0:
                self.paddle_x = 0
            elif self.paddle_x > self.WIDTH - self.PADDLE_WIDTH:
                self.paddle_x = self.WIDTH - self.PADDLE_WIDTH
            
            self.canvas.coords(self.paddle,
                self.paddle_x, self.paddle_y,
                self.paddle_x + self.PADDLE_WIDTH, self.paddle_y + self.PADDLE_HEIGHT)
            
            # Move ball
            self.ball_x += self.ball_dx
            self.ball_y += self.ball_dy
            
            # Ball collision with walls
            if self.ball_x - self.BALL_RADIUS <= 0 or self.ball_x + self.BALL_RADIUS >= self.WIDTH:
                self.ball_dx *= -1
            
            if self.ball_y - self.BALL_RADIUS <= 0:
                self.ball_dy *= -1
            
            # Ball collision with paddle
            if (self.ball_y + self.BALL_RADIUS >= self.paddle_y and
                self.ball_y - self.BALL_RADIUS <= self.paddle_y + self.PADDLE_HEIGHT and
                self.ball_x >= self.paddle_x and
                self.ball_x <= self.paddle_x + self.PADDLE_WIDTH):
                
                self.ball_dy = -abs(self.ball_dy)
                
                # Add spin based on where ball hits paddle
                hit_pos = (self.ball_x - self.paddle_x) / self.PADDLE_WIDTH
                self.ball_dx = (hit_pos - 0.5) * 8
            
            # Ball collision with bricks
            for brick in self.bricks[:]:
                if (self.ball_x + self.BALL_RADIUS >= brick['x'] and
                    self.ball_x - self.BALL_RADIUS <= brick['x'] + self.BRICK_WIDTH and
                    self.ball_y + self.BALL_RADIUS >= brick['y'] and
                    self.ball_y - self.BALL_RADIUS <= brick['y'] + self.BRICK_HEIGHT):
                    
                    # Remove brick
                    self.canvas.delete(brick['id'])
                    self.bricks.remove(brick)
                    
                    # Update score
                    self.score += brick['points']
                    self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
                    
                    # Bounce ball
                    self.ball_dy *= -1
                    
                    break
            
            # Check if all bricks destroyed
            if len(self.bricks) == 0:
                self.state = 'WON'
                self.canvas.itemconfig(self.menu_text, state='normal',
                    text=f"YOU WIN!\n\nScore: {self.score}\n\nPress SPACE for New Game")
            
            # Ball fell off screen
            if self.ball_y > self.HEIGHT:
                self.lives -= 1
                self.canvas.itemconfig(self.lives_text, text=f"Lives: {self.lives}")
                
                if self.lives <= 0:
                    self.state = 'GAME_OVER'
                    self.canvas.itemconfig(self.menu_text, state='normal',
                        text=f"GAME OVER\n\nScore: {self.score}\n\nPress SPACE to Restart")
                else:
                    # Reset ball
                    self.ball_x = self.WIDTH // 2
                    self.ball_y = self.HEIGHT // 2
                    self.ball_dx = 3
                    self.ball_dy = -3
            
            # Update ball position
            self.canvas.coords(self.ball,
                self.ball_x - self.BALL_RADIUS, self.ball_y - self.BALL_RADIUS,
                self.ball_x + self.BALL_RADIUS, self.ball_y + self.BALL_RADIUS)
        
        # Continue game loop
        self.root.after(16, self.game_loop)

def main():
    root = tk.Tk()
    game = BreakoutGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
