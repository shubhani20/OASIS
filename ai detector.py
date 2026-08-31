import pygame
import random

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 900, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Guardian Drone – Simulation")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)

# Drone properties
drone_img = pygame.Surface((40, 20))
drone_img.fill(BLUE)
drone_rect = drone_img.get_rect(center=(100, HEIGHT//2))

# Survivor/Fallen objects
targets = []
for i in range(3):  # war zone humans
    x = random.randint(WIDTH//2, WIDTH-100)
    y = random.randint(100, HEIGHT-100)
    targets.append({"pos": (x, y), "type": "survivor", "color": GREEN, "detected": False})

# One fallen person in home mode
fallen = {"pos": (WIDTH-150, HEIGHT//2), "type": "fall", "color": RED, "detected": False}
targets.append(fallen)

# Font
font = pygame.font.SysFont("Arial", 20)

# Drone state
mode = "war"  # war / home
carrying_aid = True
clock = pygame.time.Clock()

def draw_window():
    WIN.fill(WHITE)

    # Background split
    pygame.draw.rect(WIN, GRAY, (0, 0, WIDTH//2, HEIGHT))  # War zone
    pygame.draw.rect(WIN, (230, 230, 250), (WIDTH//2, 0, WIDTH//2, HEIGHT))  # Home zone
    pygame.draw.line(WIN, BLACK, (WIDTH//2, 0), (WIDTH//2, HEIGHT), 3)

    # Labels
    war_text = font.render("War/Disaster Zone", True, BLACK)
    home_text = font.render("Home/Elderly Care", True, BLACK)
    WIN.blit(war_text, (WIDTH//4 - war_text.get_width()//2, 10))
    WIN.blit(home_text, (3*WIDTH//4 - home_text.get_width()//2, 10))

    # Draw targets
    for t in targets:
        pygame.draw.circle(WIN, t["color"], t["pos"], 15)
        if t["detected"]:
            pygame.draw.circle(WIN, YELLOW, t["pos"], 25, 3)

    # Draw drone
    WIN.blit(drone_img, drone_rect)

    # Mode display
    mode_text = font.render(f"Mode: {mode.upper()}", True, BLACK)
    WIN.blit(mode_text, (10, HEIGHT-30))

    pygame.display.update()

def detect_targets():
    """Detect people in front of drone (simple proximity check)."""
    for t in targets:
        dx = abs(drone_rect.centerx - t["pos"][0])
        dy = abs(drone_rect.centery - t["pos"][y])
        if dx < 50 and dy < 50:
            t["detected"] = True
            if t["type"] == "survivor" and carrying_aid:
                return "AID"
            elif t["type"] == "fall":
                return "FALL"
    return None

# Main loop
run = True
while run:
    clock.tick(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]: drone_rect.y -= 5
    if keys[pygame.K_DOWN]: drone_rect.y += 5
    if keys[pygame.K_LEFT]: drone_rect.x -= 5
    if keys[pygame.K_RIGHT]: drone_rect.x += 5

    # Mode switching
    if keys[pygame.K_1]: mode = "war"
    if keys[pygame.K_2]: mode = "home"

    # Simulated AI detection
    result = detect_targets()
    if result == "AID":
        carrying_aid = False
        print("Detected survivor → Dropping aid package!")
    elif result == "FALL":
        print("Detected fall → Alerting caregiver!")

    draw_window()

pygame.quit()
