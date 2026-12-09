import pygame

pygame.init()

# Setup

WIDTH, HEIGHT = 800, 450

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Level 2")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# Classes

class Platform:

    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, surface, camera_x):

        pygame.draw.rect(
            surface,
            (100, 200, 100),
            (
                self.rect.x - camera_x,
                self.rect.y,
                self.rect.width,
                self.rect.height
            )
        )

# Platforms

platforms = [

    Platform(0, 400, 700, 50),

    Platform(900, 400, 700, 50),

    Platform(1800, 400, 3500, 50),

    Platform(850, 320, 120, 20),

    Platform(1200, 250, 150, 20),

    Platform(1500, 350, 150, 20),

    Platform(1900, 250, 150, 20),

    Platform(2300, 320, 150, 20),

    Platform(3000, 300, 200, 20),

    Platform(3500, 250, 200, 20)
]

# Level Objects

start_sign = pygame.Rect(50, 300, 20, 100)

checkpoint = pygame.Rect(2000, 300, 30, 100)

finish_flag = pygame.Rect(5000, 250, 100, 150)

# Player

player = pygame.Rect(100, 300, 40, 60)

spawn_x = 100
spawn_y = 300

velocity_y = 0
gravity = 0.5
jump_strength = -14

max_jumps = 2
jump_count = 0

# Enemies
enemies = [

    {
        "rect": pygame.Rect(1000, 360, 40, 40),
        "speed": 3,
        "left": 900,
        "right": 1300
    },

    {
        "rect": pygame.Rect(1800, 360, 40, 40),
        "speed": 4,
        "left": 1700,
        "right": 2100
    },

    {
        "rect": pygame.Rect(2600, 360, 40, 40),
        "speed": 3,
        "left": 2500,
        "right": 2900
    },

    {
        "rect": pygame.Rect(3400, 360, 40, 40),
        "speed": 5,
        "left": 3300,
        "right": 3700
    },

    {
        "rect": pygame.Rect(4200, 360, 40, 40),
        "speed": 4,
        "left": 4100,
        "right": 4500
    }
]

# States
level_complete = False
running = True

# Main Loop

while running:

        # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and on_ground:
                velocity_y = jump_strength

    # Left / Right Movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 8

    if keys[pygame.K_RIGHT]:
        player.x += 8

    # Gravity
    velocity_y += gravity
    player.y += int(velocity_y)

    # Platform Collision
    on_ground = False

    for platform in platforms:

        if player.colliderect(platform.rect):

            if velocity_y > 0:

                player.bottom = platform.rect.top
                velocity_y = 0
                on_ground = True



    # Enemy Movement

    for enemy in enemies:

        enemy["rect"].x += enemy["speed"]

        if enemy["rect"].x <= enemy["left"]:
            enemy["speed"] *= -1

        if enemy["rect"].x >= enemy["right"]:
            enemy["speed"] *= -1
    
      # Enemy Collision
    for enemy in enemies:

      if player.colliderect(enemy["rect"]):

        screen.fill((135, 206, 235))

        game_over_text = big_font.render(
            "GAME OVER!",
            True,
            (255, 0, 0)
        )

        screen.blit(
            game_over_text,
            (180, 170)
        )

        pygame.display.flip()
        pygame.time.wait(2000)

        running = False

     # Checkpoint
    if player.colliderect(checkpoint):

       spawn_x = checkpoint.x
       spawn_y = 300 


    # Fall Off Map

    if player.y > HEIGHT + 200:

        screen.fill((135, 206, 235))

        game_over_text = big_font.render(
            "GAME OVER!",
            True,
            (255, 0, 0)
        )

        screen.blit(game_over_text, (180, 170))

        pygame.display.flip()

        pygame.time.wait(2000)

        running = False

    # Level Complete

    if player.colliderect(finish_flag):

        level_complete = True

    if level_complete:

        screen.fill((135, 206, 235))

        win_text = big_font.render(
            "LEVEL COMPLETE!",
            True,
            (255, 255, 0)
        )

        screen.blit(win_text, (80, 170))

        pygame.display.flip()

        pygame.time.wait(2500)

        running = False

    # Camera

    camera_x = max(0, player.centerx - WIDTH // 2)

    # Draw

    screen.fill((135, 206, 235))

    # Level Title

    level_text = font.render(
        "LEVEL 2",
        True,
        (0, 0, 0)
    )

    screen.blit(level_text, (20, 20))

    # Platforms

    for platform in platforms:
        platform.draw(screen, camera_x)

    # Start Pole

    pygame.draw.rect(
        screen,
        (150, 150, 150),
        (
            start_sign.x - camera_x,
            start_sign.y,
            10,
            start_sign.height
        )
    )

    # Start Flag

    pygame.draw.polygon(
        screen,
        (0, 255, 0),
        [
            (start_sign.x - camera_x + 10, start_sign.y),
            (start_sign.x - camera_x + 60, start_sign.y + 20),
            (start_sign.x - camera_x + 10, start_sign.y + 40)
        ]
    )

    start_text = font.render(
        "START",
        True,
        (0, 0, 0)
    )

    screen.blit(
        start_text,
        (
            start_sign.x - camera_x - 10,
            start_sign.y - 50
        )
    )

    # Checkpoint

    pygame.draw.rect(
        screen,
        (255, 255, 0),
        (
            checkpoint.x - camera_x,
            checkpoint.y,
            checkpoint.width,
            checkpoint.height
        )
    )

    # Enemies

    for enemy in enemies:

        pygame.draw.rect(
            screen,
            (0, 0, 255),
            (
                enemy["rect"].x - camera_x,
                enemy["rect"].y,
                enemy["rect"].width,
                enemy["rect"].height
            )
        )

    # Finish Pole

    pygame.draw.rect(
        screen,
        (150, 150, 150),
        (
            finish_flag.x - camera_x,
            finish_flag.y,
            10,
            finish_flag.height
        )
    )

    # Finish Flag

    pygame.draw.polygon(
        screen,
        (255, 0, 0),
        [
            (finish_flag.x - camera_x + 10, finish_flag.y),
            (finish_flag.x - camera_x + 60, finish_flag.y + 20),
            (finish_flag.x - camera_x + 10, finish_flag.y + 40)
        ]
    )

    # Player

    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (
            player.x - camera_x,
            player.y,
            player.width,
            player.height
        )
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()


