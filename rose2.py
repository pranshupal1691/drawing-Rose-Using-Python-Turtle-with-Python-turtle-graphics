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
import turtle
import random
import math

def draw_watercolor_rose():
    screen = turtle.Screen()
    screen.bgcolor('white')
    screen.setup(1000, 800)
    screen.colormode(255)
    
    def create_watercolor_effect(base_color, variations=20):
        """Create watercolor effect with random color variations"""
        effects = []
        r, g, b = base_color
        
        for _ in range(variations):
            # Add random variations to create watercolor bleeding effect
            new_r = max(0, min(255, r + random.randint(-30, 30)))
            new_g = max(0, min(255, g + random.randint(-30, 30)))
            new_b = max(0, min(255, b + random.randint(-30, 30)))
            effects.append((new_r, new_g, new_b))
        
        return effects
    
    def draw_watercolor_petal(x, y, size, base_color, rotation=0):
        """Draw a petal with watercolor effect"""
        petal = turtle.Turtle()
        petal.speed(0)
        petal.hideturtle()
        
        # Get color variations for watercolor effect
        colors = create_watercolor_effect(base_color, 15)
        
        # Draw multiple overlapping shapes for watercolor effect
        for i, color in enumerate(colors):
            petal.penup()
            
            # Add slight random offset for bleeding effect
            offset_x = random.randint(-5, 5)
            offset_y = random.randint(-5, 5)
            petal.goto(x + offset_x, y + offset_y)
            
            petal.pendown()
            petal.color(color)
            petal.setheading(rotation + random.randint(-10, 10))
            
            # Vary the size slightly for organic look
            current_size = size + random.randint(-5, 5)
            
            petal.begin_fill()
            petal.circle(current_size, 60)
            petal.left(120)
            petal.circle(current_size, 60)
            petal.end_fill()
            petal.left(120)
    
    def draw_watercolor_rose_layers():
        """Draw rose with multiple watercolor layers"""
        # Define color palettes for different layers
        color_palettes = [
            (180, 50, 80),   # Deep rose
            (220, 80, 120),  # Medium rose
            (240, 120, 160), # Light rose
            (250, 180, 200)  # Very light rose
        ]
        
        sizes = [45, 35, 25, 15]
        petal_counts = [12, 8, 6, 4]
        
        for layer_idx, (base_color, size, petal_count) in enumerate(
            zip(color_palettes, sizes, petal_counts)):
            
            angle_step = 360 / petal_count
            layer_rotation = layer_idx * 22.5
            
            for i in range(petal_count):
                angle = i * angle_step + layer_rotation
                
                # Calculate petal position with slight randomness
                radius = layer_idx * 8 + random.randint(-3, 3)
                petal_x = radius * math.cos(math.radians(angle))
                petal_y = radius * math.sin(math.radians(angle))
                
                draw_watercolor_petal(petal_x, petal_y, size, base_color, angle)
    
    def draw_watercolor_background():
        """Draw watercolor background washes"""
        bg = turtle.Turtle()
        bg.speed(0)
        bg.hideturtle()
        
        # Create background washes
        wash_colors = [
            (255, 240, 245),  # Very light pink
            (240, 255, 240),  # Very light green
            (245, 245, 255),  # Very light blue
        ]
        
        for color in wash_colors:
            variations = create_watercolor_effect(color, 30)
            
            for i, wash_color in enumerate(variations):
                bg.penup()
                x = random.randint(-400, 400)
                y = random.randint(-300, 300)
                bg.goto(x, y)
                bg.pendown()
                bg.color(wash_color)
                bg.begin_fill()
                
                # Draw irregular wash shapes
                bg.setheading(random.randint(0, 360))
                for _ in range(6):
                    bg.forward(random.randint(20, 60))
                    bg.right(random.randint(45, 90))
                
                bg.end_fill()
    
    def draw_watercolor_stem():
        """Draw stem with watercolor effect"""
        stem_colors = create_watercolor_effect((80, 150, 80), 10)
        
        for i, color in enumerate(stem_colors):
            stem = turtle.Turtle()
            stem.speed(0)
            stem.hideturtle()
            
            stem.penup()
            stem.goto(random.randint(-3, 3), -40 + random.randint(-5, 5))
            stem.pendown()
            stem.color(color)
            stem.pensize(random.randint(4, 8))
            stem.setheading(270 + random.randint(-10, 10))
            stem.forward(120 + random.randint(-10, 10))
    
    def add_watercolor_details():
        """Add watercolor details like droplets and splatters"""
        detail = turtle.Turtle()
        detail.speed(0)
        detail.hideturtle()
        
        # Add water droplets
        for _ in range(15):
            x = random.randint(-200, 200)
            y = random.randint(-100, 200)
            
            detail.penup()
            detail.goto(x, y)
            detail.pendown()
            
            # Random droplet color
            droplet_colors = [(200, 150, 180), (180, 200, 150), (150, 180, 200)]
            color = random.choice(droplet_colors)
            detail.color(color)
            detail.begin_fill()
            detail.circle(random.randint(2, 8))
            detail.end_fill()
        
        # Add paint splatters
        for _ in range(8):
            x = random.randint(-300, 300)
            y = random.randint(-200, 250)
            
            splatter_color = (random.randint(150, 255), 
                            random.randint(100, 200), 
                            random.randint(150, 255))
            
            detail.penup()
            detail.goto(x, y)
            detail.pendown()
            detail.color(splatter_color)
            
            # Create irregular splatter shape
            detail.begin_fill()
            for _ in range(8):
                detail.forward(random.randint(3, 12))
                detail.right(random.randint(30, 60))
            detail.end_fill()
    
    # Draw the complete watercolor rose
    draw_watercolor_background()
    draw_watercolor_stem()
    draw_watercolor_rose_layers()
    add_watercolor_details()
    
    # Add signature
    signature = turtle.Turtle()
    signature.hideturtle()
    signature.penup()
    signature.goto(-480, -380)
    signature.color(100, 100, 100)
    signature.write('Watercolor Rose', font=('Arial', 12, 'italic'))
    
    screen.exitonclick()

draw_watercolor_rose()
import turtle
import math

def draw_geometric_rose():
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(1000, 800)
    screen.colormode(255)
    
    rose = turtle.Turtle()
    rose.speed(0)
    rose.hideturtle()
    
    def draw_golden_spiral(x, y, size, rotations=3):
        """Draw a golden spiral based on Fibonacci sequence"""
        rose.penup()
        rose.goto(x, y)
        rose.pendown()
        rose.color(255, 215, 0)  # Gold color
        rose.pensize(2)
        
        # Fibonacci sequence for golden spiral
        fib = [1, 1]
        for i in range(10):
            fib.append(fib[-1] + fib[-2])
        
        angle = 0
        for i in range(len(fib) - 1):
            radius = size * fib[i] / fib[-1]
            rose.circle(radius, 90)
            angle += 90
    
    def draw_sacred_geometry_base():
        """Draw sacred geometry patterns as base"""
        # Draw flower of life pattern
        rose.color(50, 50, 100)
        rose.pensize(1)
        
        # Central circle
        rose.penup()
        rose.goto(0, -30)
        rose.pendown()
        rose.circle(30)
        
        # Surrounding circles
        for i in range(6):
            angle = i * 60
            x = 30 * math.cos(math.radians(angle))
            y = 30 * math.sin(math.radians(angle)) - 30
            
            rose.penup()
            rose.goto(x, y)
            rose.pendown()
            rose.circle(30)
    
    def draw_geometric_petal(center_x, center_y, size, angle, sides=6):
        """Draw a geometric petal using polygons"""
        rose.penup()
        rose.goto(center_x, center_y)
        rose.setheading(angle)
        rose.forward(size * 0.7)
        
        petal_x, petal_y = rose.xcor(), rose.ycor()
        
        # Draw geometric petal shape
        rose.pendown()
        rose.color(255, 100, 150)
        rose.begin_fill()
        
        # Create petal using geometric shapes
        for i in range(sides):
            rose.forward(size * 0.8)
            rose.right(360 / sides)
        
        rose.end_fill()
        
        # Add inner geometric pattern
        rose.penup()
        rose.goto(petal_x, petal_y)
        rose.pendown()
        rose.color(255, 200, 220)
        rose.begin_fill()
        
        inner_size = size * 0.4
        for i in range(sides):
            rose.forward(inner_size)
            rose.right(360 / sides)
        
        rose.end_fill()
    
    def draw_mandala_rose():
        """Draw rose using mandala patterns"""
        # Draw multiple layers of geometric petals
        layers = [
            {'count': 12, 'size': 40, 'color': (200, 50, 100)},
            {'count': 8, 'size': 30, 'color': (255, 100, 150)},
            {'count': 6, 'size': 20, 'color': (255, 150, 200)},
            {'count': 4, 'size': 15, 'color': (255, 200, 230)}
        ]
        
        for layer_idx, layer in enumerate(layers):
            petal_count = layer['count']
            petal_size = layer['size']
            color = layer['color']
            
            angle_step = 360 / petal_count
            layer_rotation = layer_idx * 15
            
            for i in range(petal_count):
                petal_angle = i * angle_step + layer_rotation
                draw_geometric_petal(0, 0, petal_size, petal_angle, 6)
        
        # Draw central mandala
        draw_central_mandala()
    
    def draw_central_mandala():
        """Draw intricate central mandala pattern"""
        rose.penup()
        rose.goto(0, 0)
        rose.pendown()
        
        # Draw concentric geometric patterns
        for radius in [5, 10, 15]:
            rose.color(255, 255 - radius * 10, 100)
            rose.penup()
            rose.goto(0, -radius)
            rose.pendown()
            rose.circle(radius)
            
            # Add radiating lines
            for i in range(12):
                angle = i * 30
                rose.penup()
                rose.goto(0, 0)
                rose.setheading(angle)
                rose.pendown()
                rose.forward(radius)
                rose.backward(radius)
    
    def draw_geometric_stem():
        """Draw geometric stem with crystalline structure"""
        rose.color(100, 200, 100)
        rose.pensize(3)
        
        # Main stem as geometric shape
        stem_points = [
            (0, -50), (-5, -80), (0, -120), (5, -160), 
            (0, -200), (-3, -240), (0, -280)
        ]
        
        rose.penup()
        rose.goto(stem_points[0])
        rose.pendown()
        
        for point in stem_points[1:]:
            rose.goto(point)
        
        # Add geometric leaves
        draw_geometric_leaves()
    
    def draw_geometric_leaves():
        """Draw leaves using geometric patterns"""
        leaf_positions = [(-15, -150), (20, -200)]
        
        for x, y in leaf_positions:
            rose.penup()
            rose.goto(x, y)
            rose.pendown()
            rose.color(50, 150, 50)
            rose.begin_fill()
            
            # Draw leaf as geometric shape
            leaf_points = [(0, 0), (15, 10), (25, 0), (15, -10)]
            
            for point in leaf_points:
                rose.goto(x + point[0], y + point[1])
            
            rose.goto(x, y)  # Close the shape
            rose.end_fill()
            
            # Add geometric vein pattern
            rose.color(100, 200, 100)
            rose.pensize(1)
            rose.penup()
            rose.goto(x, y)
            rose.pendown()
            rose.goto(x + 25, y)
            
            # Add side veins
            for vein_x in [8, 16]:
                rose.penup()
                rose.goto(x + vein_x, y)
                rose.pendown()
                rose.goto(x + vein_x + 3, y + 5)
                rose.penup()
                rose.goto(x + vein_x, y)
                rose.pendown()
                rose.goto(x + vein_x + 3, y - 5)
    
    def add_geometric_background():
        """Add geometric background patterns"""
        bg = turtle.Turtle()
        bg.speed(0)
        bg.hideturtle()
        
        # Draw geometric grid
        bg.color(20, 20, 40)
        bg.pensize(1)
        
        # Vertical lines
        for x in range(-400, 401, 50):
            bg.penup()
            bg.goto(x, -400)
            bg.pendown()
            bg.goto(x, 400)
        
        # Horizontal lines
        for y in range(-400, 401, 50):
            bg.penup()
            bg.goto(-400, y)
            bg.pendown()
            bg.goto(400, y)
        
        # Add geometric decorations in corners
        corner_positions = [(-300, 250), (300, 250), (-300, -250), (300, -250)]
        
        for x, y in corner_positions:
            bg.penup()
            bg.goto(x, y)
            bg.pendown()
            bg.color(100, 50, 150)
            
            # Draw geometric decoration
            for i in range(8):
                bg.forward(20)
                bg.right(45)
    
    # Draw the complete geometric rose
    add_geometric_background()
    draw_sacred_geometry_base()
    draw_golden_spiral(-100, 100, 20)
    draw_golden_spiral(100, -100, 15)
    draw_mandala_rose()
    draw_geometric_stem()
    
    # Add title
    title = turtle.Turtle()
    title.hideturtle()
    title.penup()
    title.goto(-150, 350)
    title.color(255, 255, 255)
    title.write('Sacred Geometry Rose', font=('Arial', 18, 'bold'))
    
    screen.exitonclick()

draw_geometric_rose()
import turtle

def draw_pixel_rose():
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(800, 600)
    screen.colormode(255)
    
    # Define pixel size
    pixel_size = 10
    
    # Rose pattern as a 2D array (1 = pixel, 0 = empty)
    rose_pattern = [
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
        [0,0,0,1,1,2,2,2,2,1,1,0,0,0],
        [0,0,1,2,2,3,3,3,3,2,2,1,0,0],
        [0,1,2,2,3,3,4,4,3,3,2,2,1,0],
        [0,1,2,3,3,4,4,4,4,3,3,2,1,0],
        [1,2,2,3,4,4,5,5,4,4,3,2,2,1],
        [1,2,3,3,4,5,5,5,5,4,3,3,2,1],
        [1,2,3,4,4,5,6,6,5,4,4,3,2,1],
        [1,2,3,4,5,5,6,6,5,5,4,3,2,1],
        [0,1,2,3,4,5,5,5,5,4,3,2,1,0],
        [0,1,2,3,3,4,4,4,4,3,3,2,1,0],
        [0,0,1,2,2,3,3,3,3,2,2,1,0,0],
        [0,0,0,1,1,2,2,2,2,1,1,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
    ]
    
    # Stem pattern
    stem_pattern = [
        [0,0,0,0,0,0,1,1,0,0,0,0,0,0],
        [0,0,0,0,0,0,1,1,0,0,0,0,0,0],
        [0,0,0,0,0,0,1,1,0,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
        [0,0,0,0,1,1,1,1,1,1,0,0,0,0],
        [0,0,0,1,1,1,1,1,1,1,1,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,1,0,0,0,0,0],
    ]
    
    # Leaf patterns
    leaf_pattern_left = [
        [0,0,1,1,1,0],
        [0,1,1,2,2,1],
        [1,1,2,2,2,1],
        [1,2,2,2,1,0],
        [0,1,1,1,0,0],
    ]
    
    leaf_pattern_right = [
        [0,1,1,1,0,0],
        [1,2,2,1,1,0],
        [1,2,2,2,1,1],
        [0,1,2,2,1,1],
        [0,0,1,1,1,0],
    ]
    
    def get_pixel_color(value):
        """Get color based on pixel value"""
        color_map = {
            0: (0, 0, 0),        # Black (transparent)
            1: (139, 0, 0),      # Dark red
            2: (220, 20, 60),    # Crimson
            3: (255, 69, 0),     # Red orange
            4: (255, 105, 180),  # Hot pink
            5: (255, 182, 193),  # Light pink
            6: (255, 255, 255),  # White (center)
        }
        return color_map.get(value, (0, 0, 0))
    
    def get_stem_color(value):
        """Get color for stem pixels"""
        stem_colors = {
            0: (0, 0, 0),        # Black (transparent)
            1: (34, 139, 34),    # Forest green
            2: (50, 205, 50),    # Lime green
        }
        return stem_colors.get(value, (0, 0, 0))
    
    def draw_pixel(x, y, color):
        """Draw a single pixel"""
        if color == (0, 0, 0):  # Skip black pixels
            return
        
        pixel = turtle.Turtle()
        pixel.speed(0)
        pixel.hideturtle()
        pixel.penup()
        pixel.goto(x, y)
        pixel.pendown()
        pixel.color(color)
        pixel.begin_fill()
        
        # Draw square pixel
        for _ in range(4):
            pixel.forward(pixel_size)
            pixel.right(90)
        
        pixel.end_fill()
    
    def draw_pattern(pattern, start_x, start_y, color_func):
        """Draw a pattern using pixels"""
        for row_idx, row in enumerate(pattern):
            for col_idx, pixel_value in enumerate(row):
                if pixel_value > 0:
                    x = start_x + col_idx * pixel_size
                    y = start_y - row_idx * pixel_size
                    color = color_func(pixel_value)
                    draw_pixel(x, y, color)
    
    def add_pixel_effects():
        """Add pixel art effects like shadows and highlights"""
        effect = turtle.Turtle()
        effect.speed(0)
        effect.hideturtle()
        
        # Add shadow pixels
        shadow_positions = [
            (50, -20), (60, -30), (70, -40), (80, -50),
            (90, -60), (100, -70), (110, -80)
        ]
        
        for x, y in shadow_positions:
            draw_pixel(x, y, (50, 50, 50))  # Dark gray shadow
        
        # Add highlight pixels
        highlight_positions = [
            (-30, 80), (-20, 70), (-10, 60), (0, 50),
            (10, 40), (20, 30)
        ]
        
        for x, y in highlight_positions:
            draw_pixel(x, y, (255, 255, 200))  # Light yellow highlight
    
    def add_pixel_background():
        """Add pixelated background pattern"""
        bg = turtle.Turtle()
        bg.speed(0)
        bg.hideturtle()
        
        #
