import pygame

WIDTH = 500
HEIGHT = 600

PINK = (247, 220, 235)
PURPLE = (112, 72, 139)
WHITE = (255, 255, 255)

def show_instructions(screen):
    title_font = pygame.font.SysFont("arial", 42, bold=True)
    text_font = pygame.font.SysFont("arial", 25)
    small_font = pygame.font.SysFont("arial", 21)

    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()

    while True:
        elapsed = (pygame.time.get_ticks() - start_time) // 1000
        remaining = max(0, 10 - elapsed)

        if remaining == 0:
            return "start"

        screen.fill(PINK)

        pygame.draw.rect(
            screen, WHITE, (35, 130, 430, 350),
            border_radius=20
        )

        title = title_font.render("HOW TO PLAY", True, PURPLE)
        screen.blit(title, title.get_rect(center=(250, 80)))

        rules = [
            "LEFT / RIGHT - Move",
            "DOWN - Fall faster",
            "UP - Rotate",
            "Fill rows to get points!",
            "Use the controller bonus!"
        ]

        for i, rule in enumerate(rules):
            text = text_font.render(rule, True, PURPLE)
            screen.blit(text, (65, 165 + i * 55))

        timer = small_font.render(
            f"Starting in {remaining} seconds...", True, PURPLE
        )
        screen.blit(timer, timer.get_rect(center=(250, 515)))

        skip = small_font.render(
            "Press ENTER to skip", True, PURPLE
        )
        screen.blit(skip, skip.get_rect(center=(250, 550)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "start"

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bus Tetris - Instructions")

    result = show_instructions(screen)
    print("Selected:", result)

    pygame.quit()