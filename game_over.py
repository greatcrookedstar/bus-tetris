import pygame
from settings import WIDTH, HEIGHT, FPS

PINK = (247, 220, 235)
PURPLE = (140, 90, 170)
WHITE = (255, 255, 255)

def show_game_over(screen, score):
    title_font = pygame.font.SysFont(
        "arial", 48
    )

    text_font = pygame.font.SysFont(
        "arial", 30
    )

    restart_button = pygame.Rect(
        WIDTH // 2 - 125, 360, 250, 60
    )

    menu_button = pygame.Rect(
        WIDTH // 2 - 125, 440, 250, 60
    )

    clock = pygame.time.Clock()

    while True:
        screen.fill(PINK)

        title = title_font.render(
            "GAME OVER!", True, PURPLE
        )

        screen.blit(
            title,
            title.get_rect(
                center=(WIDTH // 2, 140)
            )
        )

        score_text = text_font.render(
            f"Score: {score}", True, PURPLE
        )

        screen.blit(
            score_text,
            score_text.get_rect(
                center=(WIDTH // 2, 250)
            )
        )

        for button, label in [
            (restart_button, "RESTART"),
            (menu_button, "MENU")
        ]:
            pygame.draw.rect(
                screen, PURPLE, button,
                border_radius=15
            )

            text = text_font.render(
                label, True, WHITE
            )

            screen.blit(
                text,
                text.get_rect(center=button.center)
            )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:

                    if restart_button.collidepoint(
                        event.pos
                    ):
                        return "restart"

                    if menu_button.collidepoint(
                        event.pos
                    ):
                        return "menu"

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    pygame.init()

    screen = pygame.display.set_mode(
        (WIDTH, HEIGHT)
    )

    show_game_over(screen, 350)

    pygame.quit()