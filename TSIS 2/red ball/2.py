
import pygame

# Initialize Pygame
pygame.init()

# Create the game window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Moving Ball with Fading Trail")

# Colors
WHITE = (255, 255, 255)
PINK = (255, 105, 180)

# Ball settings
x = 400
y = 300
radius = 25
STEP = 20

trail = []
MAX_TRAIL_LENGTH = 15

# Game loop settings
running = True
clock = pygame.time.Clock()

while running:

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Get keyboard input
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= STEP

    if keys[pygame.K_RIGHT]:
        x += STEP

    if keys[pygame.K_UP]:
        y -= STEP

    if keys[pygame.K_DOWN]:
        y += STEP

    # Keep the ball inside the window
    x = max(radius, min(800 - radius, x))
    y = max(radius, min(600 - radius, y))

    # Store the current ball position
    trail.append((x, y))

    if len(trail) > MAX_TRAIL_LENGTH:
        trail.pop(0)

    # Clear the screen
    screen.fill(WHITE)

    for i, pos in enumerate(trail):
        fade = (i + 1) / len(trail)

        trail_radius = max(2, int(5 * fade))
        green = int(105 + 150 * (1 - fade))
        blue = int(180 + 75 * (1 - fade))
        trail_color = (255, green, blue)

        pygame.draw.circle(
            screen,
            trail_color,
            pos,
            trail_radius
        )

    # Draw the ball
    pygame.draw.circle(screen, PINK, (x, y), radius)

    # Update the display
    pygame.display.flip()

    # Control FPS
    clock.tick(60)

# Quit Pygame
pygame.quit()
