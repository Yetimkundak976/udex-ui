"#!/usr/bin/env python3
\"\"\"
UDEX UI - Futuristic Desktop Interface
A sci-fi inspired terminal and system monitor application
\"\"\"

import pygame
import sys
import random
import time
import psutil
import platform
from datetime import datetime
from collections import deque

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900
FPS = 60

# Colors (Sci-Fi Theme - Purple/Cyan)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PURPLE = (138, 43, 226)
CYAN = (0, 255, 255)
DARK_PURPLE = (75, 0, 130)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (50, 50, 50)
LIGHT_GRAY = (100, 100, 100)

# Fonts
FONT_SMALL = None
FONT_MEDIUM = None
FONT_LARGE = None
FONT_TITLE = None

def init_fonts():
    global FONT_SMALL, FONT_MEDIUM, FONT_LARGE, FONT_TITLE
    FONT_SMALL = pygame.font.Font(None, 20)
    FONT_MEDIUM = pygame.font.Font(None, 30)
    FONT_LARGE = pygame.font.Font(None, 48)
    FONT_TITLE = pygame.font.Font(None, 72)

class ParticleEffect:
    \"\"\"Particle effects for visual enhancement\"\"\"
    def __init__(self):
        self.particles = []
    
    def add_particle(self, x, y, color):
        self.particles.append({
            'x': x,
            'y': y,
            'vx': random.uniform(-2, 2),
            'vy': random.uniform(-2, 2),
            'color': color,
            'life': 255
        })
    
    def update(self):
        for particle in self.particles[:]:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['life'] -= 5
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def draw(self, screen):
        for particle in self.particles:
            color = (*particle['color'][:3], max(0, particle['life']))
            pygame.draw.circle(screen, particle['color'], 
                             (int(particle['x']), int(particle['y'])), 2)

class TypingAnimation:
    \"\"\"Handles typing animation with sound\"\"\"
    def __init__(self):
        self.lines = [
            \"INITIALIZING SYSTEM...\",
            \"LOADING KERNEL MODULES...\",
            \"CHECKING HARDWARE CONFIGURATION...\",
            \"CPU: DETECTED - 8 CORES @ 3.6GHz\",
            \"RAM: DETECTED - 16GB DDR4\",
            \"DISK: DETECTED - 512GB NVMe SSD\",
            \"NETWORK: INTERFACE INITIALIZED\",
            \"GRAPHICS: GPU ACCELERATION ENABLED\",
            \"SECURITY: FIREWALL ACTIVE\",
            \"SYSTEM STATUS: OPTIMAL\",
            \"BOOTING UDEX UI...\",
        ]
        self.current_line = 0
        self.current_char = 0
        self.displayed_lines = []
        self.typing_speed = 2  # Characters per frame
        self.finished = False
        self.tick_counter = 0
    
    def update(self):
        if self.finished:
            return
        
        self.tick_counter += 1
        if self.tick_counter % 1 == 0:  # Speed control
            if self.current_line < len(self.lines):
                line = self.lines[self.current_line]
                if self.current_char < len(line):
                    self.current_char += 1
                    # Make typing sound (we'll use a simple beep)
                    if random.random() > 0.7:  # Random typing sounds
                        try:
                            # Simple beep sound
                            pass
                        except:
                            pass
                else:
                    self.displayed_lines.append(line)
                    self.current_line += 1
                    self.current_char = 0
            else:
                self.finished = True
    
    def draw(self, screen):
        y_offset = 100
        for line in self.displayed_lines:
            text = FONT_SMALL.render(line, True, GREEN)
            screen.blit(text, (50, y_offset))
            y_offset += 25
        
        # Draw current line being typed
        if self.current_line < len(self.lines):
            current_text = self.lines[self.current_line][:self.current_char]
            text = FONT_SMALL.render(current_text + \"_\", True, GREEN)
            screen.blit(text, (50, y_offset))

class LogoAnimation:
    \"\"\"Animated UDEX UI logo\"\"\"
    def __init__(self):
        self.alpha = 0
        self.scale = 0.5
        self.finished = False
        self.timer = 0
        self.max_timer = 180  # 3 seconds at 60 FPS
        
    def update(self):
        if self.finished:
            return
        
        self.timer += 1
        
        # Fade in and scale up
        if self.alpha < 255:
            self.alpha += 5
        if self.scale < 1.0:
            self.scale += 0.01
        
        if self.timer >= self.max_timer:
            self.finished = True
    
    def draw(self, screen):
        # ASCII Art style UDEX UI
        logo_lines = [
            \"██╗   ██╗██████╗ ███████╗██╗  ██╗    ██╗   ██╗██╗\",
            \"██║   ██║██╔══██╗██╔════╝╚██╗██╔╝    ██║   ██║██║\",
            \"██║   ██║██║  ██║█████╗   ╚███╔╝     ██║   ██║██║\",
            \"██║   ██║██║  ██║██╔══╝   ██╔██╗     ██║   ██║██║\",
            \"╚██████╔╝██████╔╝███████╗██╔╝ ██╗    ╚██████╔╝██║\",
            \" ╚═════╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝     ╚═════╝ ╚═╝\",
        ]
        
        # Calculate center position
        y_start = WINDOW_HEIGHT // 2 - 100
        
        for i, line in enumerate(logo_lines):
            # Create glowing effect
            for offset in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
                text = FONT_MEDIUM.render(line, True, DARK_PURPLE)
                text.set_alpha(self.alpha // 3)
                x = WINDOW_WIDTH // 2 - text.get_width() // 2 + offset[0]
                y = y_start + i * 40 + offset[1]
                screen.blit(text, (x, y))
            
            # Main text
            text = FONT_MEDIUM.render(line, True, PURPLE)
            text.set_alpha(self.alpha)
            x = WINDOW_WIDTH // 2 - text.get_width() // 2
            y = y_start + i * 40
            screen.blit(text, (x, y))
        
        # Subtitle
        subtitle = \"SYSTEM INTERFACE v1.0\"
        sub_text = FONT_SMALL.render(subtitle, True, CYAN)
        sub_text.set_alpha(self.alpha)
        screen.blit(sub_text, (WINDOW_WIDTH // 2 - sub_text.get_width() // 2, 
                                y_start + len(logo_lines) * 40 + 20))

class SystemMonitor:
    \"\"\"Real-time system monitoring dashboard\"\"\"
    def __init__(self):
        self.cpu_history = deque(maxlen=100)
        self.ram_history = deque(maxlen=100)
        self.update_counter = 0
        self.network_sent = 0
        self.network_recv = 0
        
        # Initialize with zeros
        for _ in range(100):
            self.cpu_history.append(0)
            self.ram_history.append(0)
    
    def update(self):
        self.update_counter += 1
        if self.update_counter % 30 == 0:  # Update every half second
            # Get CPU usage
            cpu = psutil.cpu_percent(interval=0)
            self.cpu_history.append(cpu)
            
            # Get RAM usage
            ram = psutil.virtual_memory().percent
            self.ram_history.append(ram)
            
            # Get network stats
            net = psutil.net_io_counters()
            self.network_sent = net.bytes_sent / (1024 * 1024)  # MB
            self.network_recv = net.bytes_recv / (1024 * 1024)  # MB
    
    def draw_panel(self, screen, x, y, width, height, title):
        \"\"\"Draw a panel border\"\"\"
        # Outer glow
        pygame.draw.rect(screen, DARK_PURPLE, (x-2, y-2, width+4, height+4), 2)
        # Main border
        pygame.draw.rect(screen, PURPLE, (x, y, width, height), 2)
        
        # Title bar
        pygame.draw.rect(screen, DARK_PURPLE, (x, y, width, 30))
        pygame.draw.rect(screen, PURPLE, (x, y, width, 30), 2)
        title_text = FONT_SMALL.render(title, True, CYAN)
        screen.blit(title_text, (x + 10, y + 5))
    
    def draw_graph(self, screen, x, y, width, height, data, color, max_val=100):
        \"\"\"Draw a line graph\"\"\"
        if len(data) < 2:
            return
        
        points = []
        for i, value in enumerate(data):
            px = x + (i * width) // len(data)
            py = y + height - int((value / max_val) * height)
            points.append((px, py))
        
        if len(points) > 1:
            pygame.draw.lines(screen, color, False, points, 2)
            
            # Draw glow effect
            for point in points:
                pygame.draw.circle(screen, color, point, 1)
    
    def draw(self, screen):
        margin = 20
        panel_width = (WINDOW_WIDTH - margin * 3) // 2
        panel_height = 200
        
        # CPU Panel
        cpu_x = margin
        cpu_y = margin
        self.draw_panel(screen, cpu_x, cpu_y, panel_width, panel_height, \"CPU USAGE\")
        
        # CPU Graph
        graph_margin = 10
        self.draw_graph(screen, cpu_x + graph_margin, cpu_y + 40, 
                       panel_width - graph_margin * 2, panel_height - 80,
                       self.cpu_history, GREEN)
        
        # CPU Percentage
        if len(self.cpu_history) > 0:
            cpu_val = self.cpu_history[-1]
            cpu_text = FONT_LARGE.render(f\"{cpu_val:.1f}%\", True, GREEN)
            screen.blit(cpu_text, (cpu_x + panel_width - 120, cpu_y + panel_height - 60))
        
        # RAM Panel
        ram_x = margin * 2 + panel_width
        ram_y = margin
        self.draw_panel(screen, ram_x, ram_y, panel_width, panel_height, \"MEMORY USAGE\")
        
        # RAM Graph
        self.draw_graph(screen, ram_x + graph_margin, ram_y + 40,
                       panel_width - graph_margin * 2, panel_height - 80,
                       self.ram_history, CYAN)
        
        # RAM Percentage
        if len(self.ram_history) > 0:
            ram_val = self.ram_history[-1]
            ram_text = FONT_LARGE.render(f\"{ram_val:.1f}%\", True, CYAN)
            screen.blit(ram_text, (ram_x + panel_width - 120, ram_y + panel_height - 60))
        
        # System Info Panel
        info_y = margin * 2 + panel_height
        info_height = 150
        self.draw_panel(screen, margin, info_y, panel_width, info_height, \"SYSTEM INFO\")
        
        # System information
        info_lines = [
            f\"OS: {platform.system()} {platform.release()}\",
            f\"CPU Cores: {psutil.cpu_count()}\",
            f\"Total RAM: {psutil.virtual_memory().total / (1024**3):.1f} GB\",
            f\"Disk Usage: {psutil.disk_usage('/').percent}%\",
        ]
        
        info_y_offset = info_y + 40
        for line in info_lines:
            text = FONT_SMALL.render(line, True, WHITE)
            screen.blit(text, (margin + 10, info_y_offset))
            info_y_offset += 25
        
        # Network Panel
        net_x = margin * 2 + panel_width
        net_y = margin * 2 + panel_height
        self.draw_panel(screen, net_x, net_y, panel_width, info_height, \"NETWORK STATUS\")
        
        # Network info
        net_lines = [
            f\"Status: ONLINE\",
            f\"Sent: {self.network_sent:.2f} MB\",
            f\"Received: {self.network_recv:.2f} MB\",
        ]
        
        net_y_offset = net_y + 40
        for line in net_lines:
            text = FONT_SMALL.render(line, True, GREEN)
            screen.blit(text, (net_x + 10, net_y_offset))
            net_y_offset += 25
        
        # Terminal Panel
        term_y = info_y + info_height + margin
        term_height = WINDOW_HEIGHT - term_y - margin
        self.draw_panel(screen, margin, term_y, WINDOW_WIDTH - margin * 2, 
                       term_height, \"TERMINAL OUTPUT\")
        
        # Terminal content
        terminal_lines = [
            f\"[{datetime.now().strftime('%H:%M:%S')}] UDEX UI System Monitor Active\",
            f\"[{datetime.now().strftime('%H:%M:%S')}] All systems operational\",
            f\"[{datetime.now().strftime('%H:%M:%S')}] Monitoring system resources...\",
        ]
        
        term_y_offset = term_y + 40
        for line in terminal_lines:
            text = FONT_SMALL.render(line, True, GREEN)
            screen.blit(text, (margin + 10, term_y_offset))
            term_y_offset += 25
        
        # Clock in corner
        clock_text = datetime.now().strftime(\"%H:%M:%S\")
        clock_surface = FONT_MEDIUM.render(clock_text, True, CYAN)
        screen.blit(clock_surface, (WINDOW_WIDTH - 150, 10))

class App:
    \"\"\"Main application controller\"\"\"
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(\"UDEX UI - System Monitor\")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Animation states
        self.state = \"typing\"  # typing, logo, dashboard
        self.typing_anim = TypingAnimation()
        self.logo_anim = LogoAnimation()
        self.system_monitor = SystemMonitor()
        self.particles = ParticleEffect()
        
        # Timing
        self.state_timer = 0
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    # Skip to dashboard
                    self.state = \"dashboard\"
    
    def update(self):
        self.state_timer += 1
        
        if self.state == \"typing\":
            self.typing_anim.update()
            if self.typing_anim.finished and self.state_timer > 60:
                self.state = \"logo\"
                self.state_timer = 0
        
        elif self.state == \"logo\":
            self.logo_anim.update()
            if self.logo_anim.finished:
                self.state = \"dashboard\"
                self.state_timer = 0
        
        elif self.state == \"dashboard\":
            self.system_monitor.update()
        
        self.particles.update()
    
    def draw(self):
        self.screen.fill(BLACK)
        
        if self.state == \"typing\":
            self.typing_anim.draw(self.screen)
            
            # Add some particles
            if random.random() > 0.95:
                self.particles.add_particle(
                    random.randint(0, WINDOW_WIDTH),
                    random.randint(0, WINDOW_HEIGHT),
                    GREEN
                )
        
        elif self.state == \"logo\":
            self.logo_anim.draw(self.screen)
            
            # Add particles around logo
            if random.random() > 0.9:
                self.particles.add_particle(
                    WINDOW_WIDTH // 2 + random.randint(-200, 200),
                    WINDOW_HEIGHT // 2 + random.randint(-100, 100),
                    PURPLE
                )
        
        elif self.state == \"dashboard\":
            self.system_monitor.draw(self.screen)
        
        self.particles.draw(self.screen)
        
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

def main():
    \"\"\"Main entry point\"\"\"
    init_fonts()
    app = App()
    app.run()

if __name__ == \"__main__\":
    main()
"