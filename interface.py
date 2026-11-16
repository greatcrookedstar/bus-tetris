import pygame

WIDTH = 800
HEIGHT = 600

BEIGE = (233, 223, 209)
CREAM = (255, 249, 240)
BROWN = (98, 81, 93)
ACCENT = (150, 125, 136)
BORDER = (211, 194, 182)

def draw_interface(screen, score, level, lines,
                   next_piece=None, controller_count=1):

    title_font = pygame.font.SysFont("arial", 30, bold=True)
    font = pygame.font.SysFont("arial", 25, bold=True)
    small_font = pygame.font.SysFont("arial", 21)

    # Фон боковой панели
    pygame.draw.rect(screen, BEIGE, (500, 0, 300, 600))

    title = title_font.render("BUS TETRIS", True, BROWN)
    screen.blit(title, title.get_rect(center=(650, 45)))

    # Счёт, уровень и заполненные линии
    stats = [
        ("SCORE", score),
        ("LEVEL", level),
        ("LINES", lines)
    ]

    for i, (name, value) in enumerate(stats):
        y = 90 + i * 85

        rect = pygame.Rect(520, y, 260, 70)

        pygame.draw.rect(
            screen, CREAM, rect, border_radius=16
        )
        pygame.draw.rect(
            screen, BORDER, rect, 2, border_radius=16
        )

        label = small_font.render(name, True, ACCENT)
        number = font.render(str(value), True, BROWN)

        screen.blit(label, (540, y + 7))
        screen.blit(number, (540, y + 35))

    # Следующая фигура
    next_rect = pygame.Rect(520, 360, 260, 100)

    pygame.draw.rect(
        screen, CREAM, next_rect, border_radius=16
    )
    pygame.draw.rect(
        screen, BORDER, next_rect, 2, border_radius=16
    )

    next_label = font.render("NEXT", True, BROWN)
    screen.blit(next_label, (540, 370))

    if next_piece is not None:
        preview = small_font.render(
            str(next_piece), True, ACCENT
        )
        screen.blit(preview, (540, 410))

    # Бонус контролёра
    bonus_rect = pygame.Rect(520, 480, 260, 85)

    pygame.draw.rect(
        screen, CREAM, bonus_rect, border_radius=16
    )
    pygame.draw.rect(
        screen, BORDER, bonus_rect, 2, border_radius=16
    )

    bonus_label = small_font.render(
        "CONTROLLER", True, BROWN
    )
    screen.blit(bonus_label, (540, 490))

    bonus_count = font.render(
        f"x {controller_count}", True, ACCENT
    )
    screen.blit(bonus_count, (540, 525))

# Отдельная проверка интерфейса
if __name__ == "__main__":
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bus Tetris - Interface")

    clock = pygame.time.Clock()
    running = True

    while running:
        screen.fill(BEIGE)

        # Временное место игрового поля
        pygame.draw.rect(
            screen, (220, 208, 196), (0, 0, 500, 500)
        )

        draw_interface(
            screen,
            score=250,
            level=2,
            lines=4,
            next_piece="T",
            controller_count=1
        )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()