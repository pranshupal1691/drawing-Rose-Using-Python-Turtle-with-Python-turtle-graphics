import turtle
import math
import random

def draw_fractal_rose():
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(1200, 900)
    screen.colormode(255)
    
    rose = turtle.Turtle()
    rose.speed(0)
    rose.hideturtle()
    
    def fractal_petal(x, y, size, depth, angle, color_intensity):
        """Draw a fractal petal with recursive smaller petals"""
        if depth <= 0 or size < 2:
            return
        
        rose.penup()
        rose.goto(x, y)
        rose.pendown()
        
        # Calculate color based on depth and intensity
        red = int(255 * color_intensity * (depth / 5))
        green = int(100 * color_intensity * (depth / 5))
        blue = int(150 * color_intensity * (depth / 5))
        rose.color(red, green, blue)
        
        rose.setheading(angle)
        rose.begin_fill()
        
        # Draw main petal shape
        rose.circle(size, 60)
        rose.left(120)
        rose.circle(size, 60)
        rose.end_fill()
        rose.left(120)
        
        # Recursively draw smaller petals
        if depth > 1:
            new_size = size * 0.6
            new_intensity = color_intensity * 0.8
            
            # Calculate positions for smaller petals
            offset_distance = size * 0.7
            for i in range(3):
                petal_angle = angle + i * 120
                new_x = x + offset_distance * math.cos(math.radians(petal_angle))
                new_y = y + offset_distance * math.sin(math.radians(petal_angle))
                
                fractal_petal(new_x, new_y, new_size, depth - 1, 
                            petal_angle + 60, new_intensity)
    
    def draw_fractal_rose_complete():
        """Draw complete fractal rose with multiple layers"""
        center_x, center_y = 0, 0
        
        # Draw multiple fractal layers
        for layer in range(3):
            layer_size = 80 - layer * 20
            layer_depth = 4 - layer
            petal_count = 6 + layer * 2
            
            for i in range(petal_count):
                angle = (360 / petal_count) * i + layer * 30
                
                # Calculate petal position
                radius = layer * 15
                petal_x = center_x + radius * math.cos(math.radians(angle))
                petal_y = center_y + radius * math.sin(math.radians(angle))
                
                fractal_petal(petal_x, petal_y, layer_size, layer_depth, 
                            angle, 1.0 - layer * 0.2)
        
        # Draw fractal stem
        draw_fractal_stem(center_x, center_y - 60)
    
    def draw_fractal_stem(x, y):
        """Draw a fractal stem with branching patterns"""
        def draw_branch(start_x, start_y, length, angle, depth, thickness):
            if depth <= 0 or length < 5:
                return
            
            rose.penup()
            rose.goto(start_x, start_y)
            rose.pendown()
            rose.color(0, int(100 + depth * 30), 0)
            rose.pensize(thickness)
            rose.setheading(angle)
            rose.forward(length)
            
            # Calculate end position
            end_x = start_x + length * math.cos(math.radians(angle))
            end_y = start_y + length * math.sin(math.radians(angle))
            
            # Draw sub-branches
            if depth > 1:
                new_length = length * 0.7
                new_thickness = max(1, thickness - 1)
                
                # Left branch
                draw_branch(end_x, end_y, new_length, angle - 30, 
                          depth - 1, new_thickness)
                # Right branch
                draw_branch(end_x, end_y, new_length, angle + 30, 
                          depth - 1, new_thickness)
        
        # Main stem
        draw_branch(x, y, 100, 270, 4, 6)
        
        # Add fractal leaves
        draw_fractal_leaves(x - 20, y - 50)
        draw_fractal_leaves(x + 20, y - 80)
    
    def draw_fractal_leaves(x, y):
        """Draw fractal leaves with self-similar patterns"""
        def leaf_fractal(lx, ly, size, angle, depth):
            if depth <= 0 or size < 3:
                return
            
            rose.penup()
            rose.goto(lx, ly)
            rose.pendown()
            rose.color(0, int(150 - depth * 20), 0)
            rose.setheading(angle)
            rose.begin_fill()
            rose.circle(size, 90)
            rose.circle(size // 2, 90)
            rose.end_fill()
            
            if depth > 1:
                new_size = size * 0.6
                offset = size * 0.8
                new_x = lx + offset * math.cos(math.radians(angle + 45))
                new_y = ly + offset * math.sin(math.radians(angle + 45))
                leaf_fractal(new_x, new_y, new_size, angle + 20, depth - 1)
        
        leaf_fractal(x, y, 25, 135, 3)
    
    draw_fractal_rose_complete()
    
    # Add fractal background pattern
    draw_fractal_background()
    
    screen.exitonclick()

def draw_fractal_background():
    """Draw fractal background elements"""
    bg = turtle.Turtle()
    bg.speed(0)
    bg.hideturtle()
    
    def spiral_fractal(x, y, size, depth):
        if depth <= 0 or size < 1:
            return
        
        bg.penup()
        bg.goto(x, y)
        bg.pendown()
        bg.color(50, 50, int(100 + depth * 20))
        bg.pensize(1)
        
        for i in range(36):
            bg.forward(size)
            bg.right(91)
            if i % 6 == 0 and depth > 1:
                current_x, current_y = bg.xcor(), bg.ycor()
                spiral_fractal(current_x, current_y, size * 0.5, depth - 1)
    
    # Add background spirals
    positions = [(-300, 200), (300, 150), (-250, -200), (280, -180)]
    for x, y in positions:
        spiral_fractal(x, y, 3, 3)

draw_fractal_rose()
