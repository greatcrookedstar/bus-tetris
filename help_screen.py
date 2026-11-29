import pygame
from settings import (
    WIDTH,
    FPS,
    BACKGROUND_COLOR,
    TEXT_COLOR
)

def show_bonus_help(screen):
    clock = pygame.time.Clock()

    title_font = pygame.font.SysFont(
        "arial", 32, bold=True
    )

    font = pygame.font.SysFont(
        "arial", 23
    )

    lines = [
        "LEFT / RIGHT - Move",
        "UP - Rotate",
        "DOWN - Move down",
        "SPACE - Hard drop",
        "P - Pause",
        "",
        "R - Remove up to 3 random passengers",
        "C - Choose one passenger",
        "Each use costs 1 bonus charge",
        "Every 2 cleared lines gives 1 charge",
        "",
        "ESC - Back"
    ]

    while True:
        screen.fill(BACKGROUND_COLOR)

        title = title_font.render(
            "HOW TO PLAY",
            True,
            TEXT_COLOR
        )

        screen.blit(
            title,
            title.get_rect(
                center=(WIDTH // 2, 55)
            )
        )

        for i, line in enumerate(lines):
            text = font.render(
                line, True, TEXT_COLOR
            )

            screen.blit(
                text, (65, 105 + i * 35)
            )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "back"

        pygame.display.flip()
        clock.tick(FPS)