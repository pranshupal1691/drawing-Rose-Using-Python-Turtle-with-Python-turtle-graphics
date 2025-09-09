import turtle
import random

pixel_size = 10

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
    color_map = {
        0: (0, 0, 0),
        1: (139, 0, 0),
        2: (220, 20, 60),
        3: (255, 69, 0),
        4: (255, 105, 180),
        5: (255, 182, 193),
        6: (255, 255, 255),
    }
    return color_map.get(value, (0, 0, 0))

def get_stem_color(value):
    stem_colors = {
        0: (0, 0, 0),
        1: (34, 139, 34),
        2: (50, 205, 50),
    }
    return stem_colors.get(value, (0, 0, 0))

def draw_pixel(x, y, color):
    if color == (0, 0, 0):
        return
    pixel = turtle.Turtle()
    pixel.speed(0)
    pixel.hideturtle()
    pixel.penup()
    pixel.goto(x, y)
    pixel.pendown()
    pixel.color(color)
    pixel.begin_fill()
    for _ in range(4):
        pixel.forward(pixel_size)
        pixel.right(90)
    pixel.end_fill()

def draw_pattern(pattern, start_x, start_y, color_func):
    for row_idx, row in enumerate(pattern):
        for col_idx, pixel_value in enumerate(row):
            if pixel_value > 0:
                x = start_x + col_idx * pixel_size
                y = start_y - row_idx * pixel_size
                color = color_func(pixel_value)
                draw_pixel(x, y, color)

def add_pixel_effects():
    effect = turtle.Turtle()
    effect.speed(0)
    effect.hideturtle()
    shadow_positions = [
        (50, -20), (60, -30), (70, -40), (80, -50),
        (90, -60), (100, -70), (110, -80)
    ]
    for x, y in shadow_positions:
        draw_pixel(x, y, (50, 50, 50))
    highlight_positions = [
        (-30, 80), (-20, 70), (-10, 60), (0, 50),
        (10, 40), (20, 30)
    ]
    for x, y in highlight_positions:
        draw_pixel(x, y, (255, 255, 200))

def draw_pixel_rose():
    def add_pixel_background():
        """Add pixelated background pattern"""
        bg = turtle.Turtle()
        bg.speed(0)
        bg.hideturtle()
        
        # Create a starry pixel background
        import random
        
        for _ in range(50):
            x = random.randint(-400, 400)
            y = random.randint(-300, 300)
            
            # Skip area where rose will be drawn
            if -100 < x < 100 and -50 < y < 150:
                continue
                
            star_color = random.choice([
                (255, 255, 255), (255, 255, 200), (200, 200, 255),
                (255, 200, 255), (200, 255, 255)
            ])
            
            draw_pixel(x, y, star_color)
    
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(800, 600)
    screen.colormode(255)

    # Calculate starting positions to center the patterns
    rose_width = len(rose_pattern[0]) * pixel_size
    rose_height = len(rose_pattern) * pixel_size
    rose_start_x = -rose_width // 2
    rose_start_y = rose_height // 2
    
    stem_width = len(stem_pattern[0]) * pixel_size
    stem_start_x = -stem_width // 2
    stem_start_y = rose_start_y - rose_height
    
    # Draw the complete pixel rose
    add_pixel_background()
    
    # Draw rose
    draw_pattern(rose_pattern, rose_start_x, rose_start_y, get_pixel_color)
    
    # Draw stem
    draw_pattern(stem_pattern, stem_start_x, stem_start_y, get_stem_color)
    
    # Draw leaves
    leaf_left_x = stem_start_x - 30
    leaf_left_y = stem_start_y - 40
    draw_pattern(leaf_pattern_left, leaf_left_x, leaf_left_y, get_stem_color)
    
    leaf_right_x = stem_start_x + 50
    leaf_right_y = stem_start_y - 70
    draw_pattern(leaf_pattern_right, leaf_right_x, leaf_right_y, get_stem_color)
    
    # Add effects
    add_pixel_effects()
    
    # Add pixel art style border
    border = turtle.Turtle()
    border.speed(0)
    border.hideturtle()
    border.color(100, 100, 100)
    border.pensize(3)
    border.penup()
    border.goto(-390, 290)
    border.pendown()
    
    # Draw pixelated border
    for _ in range(4):
        for _ in range(78):  # 780 pixels / 10 pixel size
            border.forward(10)
        border.right(90)
    
    # Add title
    title = turtle.Turtle()
    title.hideturtle()
    title.penup()
    title.goto(-100, 250)
    title.color(255, 255, 255)
    title.write('Pixel Art Rose', font=('Courier', 16, 'bold'))
    
    screen.exitonclick()

draw_pixel_rose()


