# Snowball Fight - PGZero
import pgzrun
import random

WIDTH = 800
HEIGHT = 600

player_x = WIDTH // 2
snowmen = []
snowballs = []
score = 0
game_over = False

# Create snowmen
for i in range(5):
    snowmen.append([
        random.randint(50, WIDTH - 50),
        random.randint(-500, -50),
        random.randint(2, 5)
    ])

def draw():
    screen.clear()
    screen.fill((180, 220, 255))

    # Player
    screen.draw.filled_circle((player_x, HEIGHT - 40), 20, "blue")

    # Snowballs
    for ball in snowballs:
        screen.draw.filled_circle((ball[0], ball[1]), 8, "white")

    # Snowmen
    for snowman in snowmen:
        x, y, speed = snowman
        screen.draw.filled_circle((x, y), 20, "white")
        screen.draw.filled_circle((x, y - 25), 15, "white")

    screen.draw.text(
        f"Score: {score}",
        (10, 10),
        color="black",
        fontsize=40
    )

    if game_over:
        screen.draw.text(
            "GAME OVER",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=80,
            color="red"
        )

def update():
    global score, game_over

    if game_over:
        return

    # Move snowballs
    for ball in snowballs[:]:
        ball[1] -= 8
        if ball[1] < 0:
            snowballs.remove(ball)

    # Move snowmen
    for snowman in snowmen:
        snowman[1] += snowman[2]

        if snowman[1] > HEIGHT - 60:
            game_over = True

    # Collision detection
    for ball in snowballs[:]:
        for snowman in snowmen[:]:
            dx = ball[0] - snowman[0]
            dy = ball[1] - snowman[1]

            if dx * dx + dy * dy < 25 * 25:
                if ball in snowballs:
                    snowballs.remove(ball)

                snowmen.remove(snowman)

                snowmen.append([
                    random.randint(50, WIDTH - 50),
                    random.randint(-300, -50),
                    random.randint(2, 5)
                ])

                score += 1
                break

def on_mouse_move(pos):
    global player_x
    player_x = pos[0]

def on_mouse_down():
    if not game_over:
        snowballs.append([player_x, HEIGHT - 50])

pgzrun.go()