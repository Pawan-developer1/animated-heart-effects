import pygame
import random
import math
import colorsys

# -------------------
# CONFIG
# -------------------
WIDTH, HEIGHT = 700, 700
PARTICLE_COUNT = 12000
NAME = "Love You Friends"
BG_COLOR = (10, 5, 25)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Big Heart Animation")

font_path = "LeckerliOne-Regular.ttf"
try:
    font = pygame.font.Font(font_path, 72)
except pygame.error:
    print("Font file not found. Using Arial as a fallback.")
    font = pygame.font.SysFont("Arial", 72, bold=True)

# -------------------
# Heart Point Generator
# -------------------
def heart_points(n, scale, offset):
    points = []
    for _ in range(n):
        t = random.uniform(0, 2 * math.pi)
        r = random.uniform(0.5, 1.0)
        x = scale * r * (16 * math.sin(t) ** 3)
        y = -scale * r * (13 * math.cos(t) - 5 * math.cos(2 * t) -
                          2 * math.cos(3 * t) - math.cos(4 * t))
        x += random.uniform(-1.5, 1.5)
        y += random.uniform(-1.5, 1.5)
        points.append((x + offset[0], y + offset[1]))
    return points

heart_max_width = 32
heart_max_height = 20
scale_x = (WIDTH - 50) / heart_max_width
scale_y = (HEIGHT - 50) / heart_max_height
HEART_SCALE = min(scale_x, scale_y)

heart_positions = heart_points(PARTICLE_COUNT, HEART_SCALE, (WIDTH // 2, HEIGHT // 2))

# -------------------
# Particle Class with Rainbow Colors
# -------------------
class Particle:
    def __init__(self, target):
        self.x, self.y = random.randint(0, WIDTH), random.randint(0, HEIGHT)
        self.target = target
        self.speed = random.uniform(0.02, 0.05)
        self.size = random.randint(2, 3)
        self.hue = random.random()

    def update(self, pulse_scale):
        tx, ty = self.target
        cx, cy = WIDTH // 2, HEIGHT // 2
        dist_x = tx - cx
        dist_y = ty - cy
        tx_pulsed = cx + dist_x * pulse_scale
        ty_pulsed = cy + dist_y * pulse_scale
        dx, dy = tx_pulsed - self.x, ty_pulsed - self.y
        self.x += dx * self.speed
        self.y += dy * self.speed

        # Rainbow color cycling
        self.hue += 0.002
        if self.hue > 1:
            self.hue -= 1
        r, g, b = colorsys.hsv_to_rgb(self.hue, 1, 1)
        self.color = (int(r * 255), int(g * 255), int(b * 255))

    def draw(self, surf):
        pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), self.size)

particles = [Particle(target) for target in heart_positions]

# -------------------
# Main Loop
# -------------------
running = True
clock = pygame.time.Clock()
time_counter = 0

fade_alpha = 0
scale_factor = 1.0

while running:
    screen.fill(BG_COLOR)
    time_counter += 1

    # Heart pulsing
    pulse_scale = 1 + 0.05 * math.sin(time_counter * 0.05)

    for p in particles:
        p.update(pulse_scale)
        p.draw(screen)

    # Show attractive rainbow text after ~5 seconds
    if time_counter > 300:
        fade_alpha = min(255, fade_alpha + 3)
        scale_factor = 1 + 0.05 * math.sin(time_counter * 0.1)

        text_hue = (time_counter * 0.005) % 1.0
        r, g, b = colorsys.hsv_to_rgb(text_hue, 1, 1)
        dynamic_color = (int(r * 255), int(g * 255), int(b * 255))

        text_surf = font.render(NAME, True, dynamic_color)
        text_surf.set_alpha(fade_alpha)
        scaled = pygame.transform.rotozoom(text_surf, 0, scale_factor)
        rect = scaled.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(scaled, rect)
    else:
        fade_alpha = 0
        scale_factor = 1.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
