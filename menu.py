import pygame

from settings import (
    WIDTH,
    HEIGHT,
    PURPLE,
    LIGHT_PURPLE,
    WHITE,
    FPS
)

def show_menu(screen):
    background = pygame.image.load(
        "assets/menu_background.jpg"
    )

    background = pygame.transform.smoothscale(
        background, (WIDTH, HEIGHT)
    )

    font = pygame.font.SysFont(
        "arial", 30, bold=True
    )

    play_button = pygame.Rect(
        WIDTH // 2 - 125, 330, 250, 60
    )

    exit_button = pygame.Rect(
        WIDTH // 2 - 125, 410, 250, 60
    )

    clock = pygame.time.Clock()

    while True:
        mouse_pos = pygame.mouse.get_pos()

        screen.blit(background, (0, 0))

        for button, label in [
            (play_button, "PLAY"),
            (exit_button, "EXIT")
        ]:
            color = (
                LIGHT_PURPLE
                if button.collidepoint(mouse_pos)
                else PURPLE
            )

            pygame.draw.rect(
                screen, color, button,
                border_radius=20
            )

            pygame.draw.rect(
                screen, WHITE, button, 3,
                border_radius=20
            )

            text = font.render(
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

                    if play_button.collidepoint(event.pos):
                        return "play"

                    if exit_button.collidepoint(event.pos):
                        return "exit"

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    pygame.init()

    screen = pygame.display.set_mode(
        (WIDTH, HEIGHT)
    )

    pygame.display.set_caption("Bus Tetris")

    show_menu(screen)

    pygame.quit()