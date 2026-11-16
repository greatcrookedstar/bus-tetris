import pygame

WIDTH = 500
HEIGHT = 600

PURPLE = (112, 72, 139)
LIGHT_PURPLE = (158, 111, 176)
WHITE = (255, 255, 255)

def show_game_over(screen, score):
    background = pygame.image.load(
        "assets/game_over_background.jpg"
    )
    background = pygame.transform.smoothscale(
        background, (WIDTH, HEIGHT)
    )

    title_font = pygame.font.SysFont("arial", 43, bold=True)
    text_font = pygame.font.SysFont("arial", 28, bold=True)

    restart_button = pygame.Rect(125, 405, 250, 60)
    menu_button = pygame.Rect(125, 480, 250, 60)

    clock = pygame.time.Clock()

    while True:
        screen.blit(background, (0, 0))

        # Полупрозрачная подложка для текста
        panel = pygame.Surface((420, 185), pygame.SRCALPHA)
        panel.fill((255, 240, 250, 210))
        screen.blit(panel, (40, 65))

        title = title_font.render("GAME OVER!", True, PURPLE)
        screen.blit(
            title,
            title.get_rect(center=(250, 120))
        )

        score_text = text_font.render(
            f"Score: {score}", True, PURPLE
        )
        screen.blit(
            score_text,
            score_text.get_rect(center=(250, 195))
        )

        mouse_pos = pygame.mouse.get_pos()

        for button, label in [
            (restart_button, "RESTART"),
            (menu_button, "MENU")
        ]:
            color = (
                LIGHT_PURPLE
                if button.collidepoint(mouse_pos)
                else PURPLE
            )

            pygame.draw.rect(
                screen, color, button, border_radius=18
            )
            pygame.draw.rect(
                screen, WHITE, button, 3, border_radius=18
            )

            text = text_font.render(label, True, WHITE)
            screen.blit(
                text,
                text.get_rect(center=button.center)
            )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if restart_button.collidepoint(event.pos):
                        return "restart"

                    if menu_button.collidepoint(event.pos):
                        return "menu"

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bus Tetris - Game Over")

    result = show_game_over(screen, 350)
    print("Selected:", result)

    pygame.quit()