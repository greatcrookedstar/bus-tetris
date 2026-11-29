import pygame
import random
import os
from pathlib import Path

from settings import *
from graphics import (
    load_images,
    draw_background,
    draw_person,
    draw_controller
)

from menu import show_menu
from game_over import show_game_over
from controls import handle_controls
from sound_manager import SoundManager
from records import load_record, save_record

from difficulty import (
    calculate_level,
    calculate_speed,
    calculate_points
)

from bonus_manager import BonusManager
from achievements import Achievements
from notifications import Notifications
from help_screen import show_bonus_help
from controller import get_clicked_cell

SHAPES = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(0, 0), (1, 0), (2, 0), (1, 1)],
    [(0, 0), (0, 1), (0, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (0, 2)],
    [(0, 0), (1, 0), (1, 1), (2, 1)],
    [(1, 0), (2, 0), (0, 1), (1, 1)]
]

class Game:

    def __init__(self, sounds):
        self.sounds = sounds
        self.reset()

    def reset(self):
        self.board = [
            [None] * COLS
            for _ in range(ROWS)
        ]

        self.score = 0
        self.lines = 0
        self.level = 1
        self.best_score = load_record()

        self.game_over = False
        self.bonus = BonusManager()
        self.achievements = Achievements()
        self.notifications = Notifications()

        self.piece = self.new_piece()

    def new_piece(self):
        shape = random.choice(SHAPES)[:]

        width = max(
            x for x, y in shape
        ) + 1

        return {
            "shape": shape,
            "x": (COLS - width) // 2,
            "y": 0,
            "people": random.sample(
                range(13), 4
            )
        }

    def get_cells(
        self, dx=0, dy=0, shape=None
    ):
        if shape is None:
            shape = self.piece["shape"]

        return [
            (
                self.piece["x"] + x + dx,
                self.piece["y"] + y + dy
            )
            for x, y in shape
        ]

    def valid(
        self, dx=0, dy=0, shape=None
    ):
        for x, y in self.get_cells(
            dx, dy, shape
        ):
            if x < 0 or x >= COLS:
                return False

            if y < 0 or y >= ROWS:
                return False

            if self.board[y][x] is not None:
                return False

        return True

    def move(self, dx, dy):
        if self.game_over:
            return False

        if self.valid(dx, dy):
            self.piece["x"] += dx
            self.piece["y"] += dy

            if dx != 0:
                self.sounds.play("move")

            return True

        return False

    def rotate(self):
        if self.game_over:
            return

        if self.piece["shape"] == SHAPES[1]:
            return

        rotated = [
            (-y, x)
            for x, y in self.piece["shape"]
        ]

        min_x = min(
            x for x, y in rotated
        )

        min_y = min(
            y for x, y in rotated
        )

        rotated = [
            (x - min_x, y - min_y)
            for x, y in rotated
        ]

        for offset in (0, -1, 1, -2, 2):
            if self.valid(
                dx=offset,
                shape=rotated
            ):
                self.piece["x"] += offset
                self.piece["shape"] = rotated

                self.sounds.play("rotate")
                return

    def clear_lines(self):
        remaining = [
            row for row in self.board
            if not all(
                cell is not None
                for cell in row
            )
        ]

        removed = ROWS - len(remaining)

        if removed == 0:
            return

        old_lines = self.lines

        self.board = (
            [[None] * COLS for _ in range(removed)]
            + remaining
        )

        self.score += calculate_points(
            removed, self.level)

        self.lines += removed

        self.level = calculate_level(
            self.lines
        )

        earned = (
            self.lines // 2
            - old_lines // 2
        )

        for _ in range(earned):
            self.bonus.add_bonus()

        self.best_score = save_record(
            self.score
        )

        self.sounds.play("clear")

        if earned > 0:
            self.notifications.show(
                "NEW BONUS!"
            )
        else:
            self.notifications.show(
                f"LINES CLEARED: {removed}"
            )

        self.check_achievements()

    def lock_piece(self):
        if self.game_over:
            return

        for index, (x, y) in enumerate(
            self.get_cells()
        ):
            self.board[y][x] = (
                self.piece["people"][index]
            )

        self.sounds.play("land")

        self.clear_lines()

        self.piece = self.new_piece()

        if not self.valid():
            self.game_over = True

            self.best_score = save_record(
                self.score
            )

    def step_down(self):
        if not self.move(0, 1):
            self.lock_piece()

    def hard_drop(self):
        if self.game_over:
            return

        while self.move(0, 1):
            pass

        self.lock_piece()

    def check_achievements(self):
        awards = self.achievements.check(
            self.lines,
            self.score,
            self.bonus.used
        )

        if awards:
            self.notifications.show(
                awards[-1], 3000
            )

    def remove_random(self):
        removed = self.bonus.use_random(
            self.board
        )

        if removed > 0:
            self.notifications.show(
                f"REMOVED: {removed}"
            )

            self.check_achievements()

        elif self.bonus.charges <= 0:
            self.notifications.show(
                "NO BONUSES LEFT"
            )

        else:
            self.notifications.show(
                "BUS IS EMPTY"
            )

        return removed

    def remove_selected(self, x, y):
        success = self.bonus.use_selected(
            self.board, x, y
        )

        if success:
            self.notifications.show(
                "PASSENGER REMOVED"
            )

            self.check_achievements()

        return success

def draw_button(
    screen, rect, label, active=False
):
    mouse_pos = pygame.mouse.get_pos()

    color = (
        LIGHT_PURPLE
        if active or rect.collidepoint(mouse_pos)
        else PURPLE
    )

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=12
    )

    font = pygame.font.SysFont(
        "arial", 19, bold=True
    )

    text = font.render(
        label, True, WHITE
    )

    screen.blit(
        text,
        text.get_rect(center=rect.center)
    )

def draw_game(
    screen,
    game,
    background,
    people,
    controller,
    paused,
    selecting
):
    screen.fill(BACKGROUND_COLOR)

    draw_background(
        screen, background
    )

    # Пассажиры, которые уже находятся в автобусе
    for y in range(ROWS):
        for x in range(COLS):

            person_id = game.board[y][x]

            if person_id is not None:
                draw_person(
                    screen,
                    people,
                    person_id,
                    x * CELL,
                    y * CELL
                )

    # Падающая фигура
    if not game.game_over:
        for index, (x, y) in enumerate(
            game.get_cells()
        ):
            if 0 <= y < ROWS:
                draw_person(
                    screen,
                    people,
                    game.piece["people"][index],
                    x * CELL,
                    y * CELL
                )

    font = pygame.font.SysFont(
        "arial", 23, bold=True
    )

    small_font = pygame.font.SysFont(
        "arial", 18
    )

    stats = [
        f"SCORE: {game.score}",
        f"LEVEL: {game.level}",
        f"LINES: {game.lines}",
        f"BEST: {game.best_score}"
    ]

    for i, label in enumerate(stats):
        text = font.render(
            label, True, TEXT_COLOR
        )

        screen.blit(
            text, (560, 20 + i * 38)
        )

    # Контролёр
    draw_controller(
        screen, controller, 615, 175
    )

    bonus_text = font.render(
        f"BONUSES: {game.bonus.charges}",
        True,
        TEXT_COLOR
    )

    screen.blit(
        bonus_text,
        bonus_text.get_rect(
            center=(650, 270)
        )
    )

    random_button = pygame.Rect(
        550, 300, 200, 35
    )

    select_button = pygame.Rect(
        550, 345, 200, 35
    )

    help_button = pygame.Rect(
        550, 465, 200, 35
    )

    pause_button = pygame.Rect(
        550, 510, 200, 35
    )

    draw_button(
        screen,
        random_button,
        "R - RANDOM"
    )

    draw_button(
        screen,
        select_button,
        "C - SELECT",
        selecting
    )

    draw_button(
        screen,
        help_button,
        "HOW TO PLAY"
    )

    draw_button(
        screen,
        pause_button,
        "RESUME" if paused else "PAUSE"
    )

    # Нижняя панель
    if selecting:
        instruction = "Choose a passenger"
    elif paused:
        instruction = "Game paused"
    else:
        instruction = "Arrows - Move | SPACE - Drop"

    text = small_font.render(
        instruction,
        True,
        TEXT_COLOR
    )

    screen.blit(
        text, (15, 820)
    )

    menu_text = small_font.render(
        "ESC - Back to menu",
        True,
        TEXT_COLOR
    )

    screen.blit(
        menu_text, (15, 855)
    )

    # Подсветка выбранной клетки
    if selecting:
        cell = get_clicked_cell(
            pygame.mouse.get_pos()
        )

        if cell is not None:
            x, y = cell

            if game.board[y][x] is not None:
                pygame.draw.rect(
                    screen,
                    PURPLE,
                    (
                        x * CELL,
                        y * CELL,
                        CELL,
                        CELL
                    ),
                    4
                )

    # Пауза
    if paused:
        overlay = pygame.Surface(
            (COLS*CELL,ROWS*CELL),
            pygame.SRCALPHA
        )

        overlay.fill((50, 30, 60, 130))
        screen.blit(overlay, (0, 0))

        pause_font = pygame.font.SysFont(
            "arial", 48, bold=True
        )

        text = pause_font.render(
            "PAUSED", True, WHITE
        )

        screen.blit(
            text,
            text.get_rect(center=(250, 250))
        )

    game.notifications.draw(screen)

    return (
        random_button,
        select_button,
        help_button,
        pause_button
    )

def play_game(
    screen,
    background,
    people,
    controller,
    sounds
):
    game = Game(sounds)

    clock = pygame.time.Clock()

    paused = False
    selecting = False
    fall_timer = 0

    while True:
        dt = clock.tick(FPS)

        game.notifications.update(dt)

        (
            random_button,
            select_button,
            help_button,
            pause_button
        ) = draw_game(
            screen,
            game,
            background,
            people,
            controller,
            paused,
            selecting
        )

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return "exit", game.score

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    if selecting:
                        selecting = False
                    else:
                        return "menu", game.score

                    continue

                if event.key == pygame.K_h:
                    result = show_bonus_help(screen)

                    if result == "exit":
                        return "exit", game.score

                    clock.tick()
                    fall_timer = 0
                    continue

                if game.game_over:
                    continue

                action, paused = handle_controls(
                    event, paused
                )

                if paused:
                    selecting = False
                    continue

                if event.key == pygame.K_r:
                    game.remove_random()
                    selecting = False

                elif event.key == pygame.K_c:
                    if game.bonus.charges > 0:
                        selecting = not selecting
                    else:
                        game.notifications.show(
                            "NO BONUSES LEFT"
                        )

                elif not selecting:

                    if action == "left":
                        game.move(-1, 0)

                    elif action == "right":
                        game.move(1, 0)

                    elif action == "down":
                        game.step_down()
                        fall_timer = 0

                    elif action == "rotate":
                        game.rotate()

                    elif action == "drop":
                        game.hard_drop()
                        fall_timer = 0

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button != 1:
                    continue

                if help_button.collidepoint(event.pos):
                    result = show_bonus_help(screen)

                    if result == "exit":
                        return "exit", game.score

                    clock.tick()
                    fall_timer = 0

                elif pause_button.collidepoint(event.pos):
                    paused = not paused
                    selecting = False

                elif not paused and not game.game_over:

                    if random_button.collidepoint(event.pos):
                        game.remove_random()
                        selecting = False

                    elif select_button.collidepoint(event.pos):
                        if game.bonus.charges > 0:
                            selecting = not selecting
                        else:
                            game.notifications.show(
                                "NO BONUSES LEFT"
                            )

                    elif selecting:
                        cell = get_clicked_cell(
                            event.pos
                        )

                        if cell is not None:
                            x, y = cell

                            if game.remove_selected(x, y):
                                selecting = False

        # Автоматическое падение
        if not paused and not selecting:
            if not game.game_over:

                fall_timer += dt

                if fall_timer >= calculate_speed(
                    game.level
                ):
                    game.step_down()
                    fall_timer = 0

        draw_game(
            screen,
            game,
            background,
            people,
            controller,
            paused,
            selecting
        )

        pygame.display.flip()

        if game.game_over:
            return "game_over", game.score

def main():

    os.chdir(
        Path(__file__).resolve().parent
    )

    pygame.init()

    screen = pygame.display.set_mode(
        (WIDTH, HEIGHT)
    )

    pygame.display.set_caption("Bus Tetris")

    background, people, controller = (
        load_images()
    )

    sounds = SoundManager()

    sounds.load_sound("move", "move.wav")
    sounds.load_sound("rotate", "rotate.wav")
    sounds.load_sound("land", "land.wav")
    sounds.load_sound("clear", "clear.wav")

    sounds.play_music()

    state = "menu"
    score = 0

    while state != "exit":
        if state == "menu":
            state = show_menu(screen)

        elif state == "play":
            state, score = play_game(
                screen,
                background,
                people,
                controller,
                sounds
            )

        elif state == "game_over":
            state = show_game_over(
                screen, score
            )

            if state == "restart":
                state = "play"

        else:
            state = "exit"

    sounds.stop_music()

    pygame.quit()

if __name__ == "__main__":
    main()