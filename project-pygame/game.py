
import pygame
import random

# ---------- Setup ----------
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Catcher")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
ROCK_COLOR = (150, 150, 160)
RED = (255, 90, 90)

PLAYER_SPEED = 8
ITEM_SIZE = 30
START_LIVES = 3

best_score = 0


def reset_game():
    global player, score, lives, items, spawn_timer

    player = pygame.Rect(
        WIDTH // 2 - 40,
        HEIGHT - 60,
        80,
        30
    )

    score = 0
    lives = START_LIVES
    items = []
    spawn_timer = 0


def draw_text(text, the_font, color, center_y):
    surface = the_font.render(text, True, color)
    screen.blit(
        surface,
        surface.get_rect(center=(WIDTH // 2, center_y))
    )


def spawn_item():
    kind = "rock" if random.random() < 0.3 else "star"

    x = random.randint(0, WIDTH - ITEM_SIZE)

    rect = pygame.Rect(
        x,
        -ITEM_SIZE,
        ITEM_SIZE,
        ITEM_SIZE
    )

    items.append({
        "rect": rect,
        "kind": kind
    })


# ---------- Start Game ----------
reset_game()

state = "start"
running = True

# ---------- Game Loop ----------
while running:

    # ===== 1. EVENTS =====
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:

                if state in ("start", "game_over"):
                    reset_game()
                    state = "playing"

    # ===== 2. UPDATE =====
    if state == "playing":

        # Move basket
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        player.clamp_ip(screen.get_rect())

        # Difficulty
        fall_speed = 4 + score // 8
        spawn_delay = max(20, 50 - score)

        # Spawn objects
        spawn_timer += 1

        if spawn_timer >= spawn_delay:
            spawn_timer = 0
            spawn_item()

        # Move objects and check collisions
        for item in items[:]:

            item["rect"].y += fall_speed

            if item["rect"].colliderect(player):

                if item["kind"] == "star":
                    score += 1
                else:
                    lives -= 1

                items.remove(item)

            elif item["rect"].top > HEIGHT:

                if item["kind"] == "star":
                    lives -= 1

                items.remove(item)

        # Game over
        if lives <= 0:
            best_score = max(best_score, score)
            state = "game_over"

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":

        draw_text("STAR CATCHER", big_font, GOLD, 230)
        draw_text(
            "LEFT / RIGHT arrows to move the basket",
            font, WHITE, 320
        )
        draw_text("Catch stars, dodge rocks!", font, WHITE, 360)
        draw_text("Press SPACE to start", font, WHITE, 430)

    elif state == "playing":

        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            player,
            border_radius=8
        )

        for item in items:

            if item["kind"] == "star":

                pygame.draw.circle(
                    screen,
                    GOLD,
                    item["rect"].center,
                    ITEM_SIZE // 2
                )

            else:

                pygame.draw.rect(
                    screen,
                    ROCK_COLOR,
                    item["rect"],
                    border_radius=6
                )

        screen.blit(
            font.render(f"Score: {score}", True, WHITE),
            (10, 10)
        )

        screen.blit(
            font.render(f"Lives: {lives}", True, RED),
            (WIDTH - 130, 10)
        )

    elif state == "game_over":

        draw_text("GAME OVER", big_font, RED, 230)
        draw_text(f"Score: {score}", font, WHITE, 320)
        draw_text(f"Best: {best_score}", font, GOLD, 360)
        draw_text(
            "Press SPACE to play again",
            font, WHITE, 430
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
