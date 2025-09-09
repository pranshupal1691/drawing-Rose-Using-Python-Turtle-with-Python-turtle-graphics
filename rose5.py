import turtle

def draw_ascii_rose():
    screen = turtle.Screen()
    screen.bgcolor('black')
    screen.setup(1200, 800)
    
    # ASCII art rose pattern
    ascii_rose = [
        "                    @@@@@@@@@@                    ",
        "                @@@@@@@@@@@@@@@@                ",
        "              @@@@@@@@@@@@@@@@@@@@              ",
        "            @@@@@@@@@@@@@@@@@@@@@@@@            ",
        "          @@@@@@@@@@@@@@@@@@@@@@@@@@@@          ",
        "        @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@        ",
        "      @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@      ",
        "    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@    ",
        "  @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@  ",
        "@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@",
        "@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@",
        "  @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@  ",
        "    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@    ",
        "      @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@      ",
        "        @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@        ",
        "          @@@@@@@@@@@@@@@@@@@@@@@@@@@@          ",
        "            @@@@@@@@@@@@@@@@@@@@@@@@            ",
        "              @@@@@@@@@@@@@@@@@@@@              ",
        "                @@@@@@@@@@@@@@@@                ",
        "                    @@@@@@@@@@                  ",
        "                        ||                      ",
        "                        ||                      ",
        "                        ||                      ",
        "                        ||                      ",
        "                        ||                      ",
        "                      \\||/                     ",
        "                       \\|/                     ",
        "                        \\                      ",
    ]
    
    def draw_ascii_art():
        """Draw ASCII art using turtle graphics"""
        writer = turtle.Turtle()
        writer.speed(0)
        writer.hideturtle()
        writer.color('red')
        writer.penup()
        
        # Calculate starting position
        start_y = len(ascii_rose) * 10 // 2
        
        for line_num, line in enumerate(ascii_rose):
            y_pos = start_y - line_num * 15
            x_pos = -len(line) * 3
            
            writer.goto(x_pos, y_pos)
            
            # Color different parts differently
            if '||' in line or '\\' in line or '/' in line:
                writer.color('green')  # Stem
            else:
                writer.color('red')    # Rose
            
            writer.write(line, font=('Courier', 8, 'normal'))
    
    draw_ascii_art()
    screen.exitonclick()

draw_ascii_rose()