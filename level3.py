import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 450

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Stealth Mission - Level 3")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)
small_font = pygame.font.SysFont(None, 26)
button_font = pygame.font.SysFont(None, 32)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 180, 0)
RED = (220, 0, 0)
BLUE = (0, 100, 255)
GRAY = (100, 100, 100)
YELLOW = (255, 220, 0)
SKY = (180, 220, 255)

# Settings you can change to make the game easier or harder
player_speed = 4
START_LIVES = 3

# Sudden attack settings (60 frames = 1 second)
ATTACK_MIN_WAIT = 120     # shortest wait between attacks
ATTACK_MAX_WAIT = 360     # longest wait between attacks
ATTACK_WARNING = 45       # frames the warning flashes before it strikes
ATTACK_ACTIVE = 18        # frames the attack is dangerous

# Key and exit
key = pygame.Rect(350, 350, 20, 20)
exit_door = pygame.Rect(730, 350, 50, 70)

# Play Again Button
play_again_button = pygame.Rect(300, 260, 200, 55)

# Walls
walls = [
    pygame.Rect(150, 0, 30, 250),
    pygame.Rect(300, 150, 30, 300),
    pygame.Rect(450, 0, 30, 250),
    pygame.Rect(600, 250, 30, 200)
]


# Reset game function
def reset_game():

    global player, enemies, key_collected
    global game_over, won
    global lives, attacks, attack_timer, dodged

    # Reset player
    player = pygame.Rect(50, 50, 35, 35)

    # Reset enemies
    # axis "x" = moves left/right, axis "y" = moves up/down
    # low and high are where the enemy turns around
    enemies = [
        {
            "rect": pygame.Rect(225, 200, 35, 35),
            "speed": 2,
            "axis": "y",
            "low": 40,
            "high": 380
        },
        {
            "rect": pygame.Rect(360, 290, 35, 35),
            "speed": 2,
            "axis": "x",
            "low": 335,
            "high": 415
        },
        {
            "rect": pygame.Rect(520, 150, 35, 35),
            "speed": -3,
            "axis": "y",
            "low": 40,
            "high": 380
        },
        {
            "rect": pygame.Rect(660, 150, 35, 35),
            "speed": 3,
            "axis": "x",
            "low": 640,
            "high": 755
        }
    ]

    # Reset game status
    key_collected = False
    game_over = False
    won = False

    # Reset lives and attacks
    lives = START_LIVES
    attacks = []
    attack_timer = random.randint(ATTACK_MIN_WAIT, ATTACK_MAX_WAIT)
    dodged = 0


# Lose a life and go back to the start
def lose_life():

    global lives, player, game_over

    lives = lives - 1

    if lives <= 0:
        game_over = True
    else:
        player = pygame.Rect(50, 50, 35, 35)


# Make a random sudden attack
def make_attack():

    # Pick a random type of attack
    attack_type = random.choice(["row", "column", "blast"])

    
    aimed = random.randint(1, 5) <= 5

    if attack_type == "row":
        # A laser across the whole screen
        if aimed:
            y = player.centery - 20
        else:
            y = random.randint(0, HEIGHT - 40)
        rect = pygame.Rect(0, y, WIDTH, 40)

    elif attack_type == "column":
        # A laser from top to bottom
        if aimed:
            x = player.centerx - 20
        else:
            x = random.randint(0, WIDTH - 40)
        rect = pygame.Rect(x, 0, 40, HEIGHT)

    else:
        # A square blast
        if aimed:
            x = player.centerx - 65
            y = player.centery - 65
        else:
            x = random.randint(0, WIDTH - 130)
            y = random.randint(0, HEIGHT - 130)
        rect = pygame.Rect(x, y, 130, 130)

    # The timer counts down. The attack is dangerous in the last frames.
    attack = {
        "rect": rect,
        "timer": ATTACK_WARNING + ATTACK_ACTIVE,
        "hit": False
    }

    return attack


# Start the game
reset_game()

running = True

while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Play Again button click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                if game_over or won:
                    if play_again_button.collidepoint(event.pos):
                        reset_game()

    if not game_over and not won:

        # Player movement (arrow keys or WASD)
        keys = pygame.key.get_pressed()

        # Move left/right first, then undo if we hit a wall
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += player_speed

        for wall in walls:
            if player.colliderect(wall):

                if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                    player.x += player_speed

                if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                    player.x -= player_speed

        # Then move up/down, and undo if we hit a wall
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= player_speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += player_speed

        for wall in walls:
            if player.colliderect(wall):

                if keys[pygame.K_UP] or keys[pygame.K_w]:
                    player.y += player_speed

                if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                    player.y -= player_speed

        # Screen boundaries
        player.clamp_ip(screen.get_rect())

        # Enemy movement
        for enemy in enemies:

            if enemy["axis"] == "x":
                enemy["rect"].x += enemy["speed"]

                if enemy["rect"].x > enemy["high"] or enemy["rect"].x < enemy["low"]:
                    enemy["speed"] *= -1

            else:
                enemy["rect"].y += enemy["speed"]

                if enemy["rect"].y > enemy["high"] or enemy["rect"].y < enemy["low"]:
                    enemy["speed"] *= -1

        # Collect key
        if not key_collected and player.colliderect(key):
            key_collected = True

        # Check enemy collision
        for enemy in enemies:
            if player.colliderect(enemy["rect"]):
                lose_life()
                break

        # Sudden attacks: count down, then start a new one
        attack_timer -= 1

        if attack_timer <= 0:
            attacks.append(make_attack())
            attack_timer = random.randint(ATTACK_MIN_WAIT, ATTACK_MAX_WAIT)

        # Update each attack. Keep the ones that are not finished yet.
        remaining_attacks = []

        for attack in attacks:

            attack["timer"] -= 1

            # Dangerous only in the last frames
            if attack["timer"] <= ATTACK_ACTIVE and not attack["hit"]:
                if player.colliderect(attack["rect"]):
                    attack["hit"] = True
                    lose_life()

            if attack["timer"] > 0:
                remaining_attacks.append(attack)
            elif not attack["hit"]:
                dodged += 1

        attacks = remaining_attacks

        # Check exit
        if not game_over and player.colliderect(exit_door) and key_collected:
            won = True

    # Draw background
    screen.fill(SKY)

    # Draw walls
    for wall in walls:
        pygame.draw.rect(screen, GRAY, wall)

    # Draw key
    if not key_collected:
        pygame.draw.rect(screen, YELLOW, key)

    # Draw exit
    pygame.draw.rect(screen, BLUE, exit_door)

    # Draw attacks
    for attack in attacks:

        if attack["timer"] <= ATTACK_ACTIVE:
            # Dangerous: solid red
            pygame.draw.rect(screen, RED, attack["rect"])

        elif (attack["timer"] // 5) % 2 == 0:
            # Warning: flashing red outline
            pygame.draw.rect(screen, RED, attack["rect"], 3)

    # Draw player
    pygame.draw.rect(screen, GREEN, player)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy["rect"])

    # Instructions
    title = font.render("LEVEL 3 - ESCAPE MISSION", True, BLACK)
    screen.blit(title, (20, 10))

    lives_text = small_font.render("Lives: " + str(lives), True, BLACK)
    screen.blit(lives_text, (660, 10))

    dodged_text = small_font.render("Dodged: " + str(dodged), True, BLACK)
    screen.blit(dodged_text, (660, 34))

    if not key_collected:
        message = font.render("Find the key!", True, BLACK)
    else:
        message = font.render("Key collected! Find the exit!", True, BLACK)

    screen.blit(message, (20, 410))

    # Game over screen
    if game_over:

        message = font.render("GAME OVER!", True, RED)
        screen.blit(message, (330, 180))

    # Level complete screen
    if won:

        message = font.render("LEVEL COMPLETE!", True, GREEN)
        screen.blit(message, (300, 180))

    # Play Again button
    if game_over or won:

        pygame.draw.rect(
            screen,
            BLUE,
            play_again_button,
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            WHITE,
            play_again_button,
            3,
            border_radius=10
        )

        button_text = button_font.render(
            "PLAY AGAIN",
            True,
            WHITE
        )

        text_rect = button_text.get_rect(
            center=play_again_button.center
        )

        screen.blit(button_text, text_rect)

    # Update display
    pygame.display.flip()

    clock.tick(60)

# Close pygame
pygame.quit()