import pygame
from settings import CELL, ROWS, COLS

def load_images():
    background = pygame.image.load(
        "assets/bus_background.jpg"
    ).convert()

    people = []

    for i in range(1, 14):
        image = pygame.image.load(
            f"assets/person_{i:02d}.jpg"
        ).convert()

        people.append(image)

    controller = pygame.image.load(
        "assets/controller.jpg"
    ).convert()

    return background, people, controller

def draw_background(screen, background):
    width = COLS * CELL
    height = ROWS * CELL

    background = pygame.transform.scale(
        background, (width, height)
    )

    screen.blit(background, (0, 0))

    for x in range(0, width, CELL):
        pygame.draw.line(
            screen, (190, 175, 200),
            (x, 0), (x, height - 1), 1
        )

    for y in range(0, height, CELL):
        pygame.draw.line(
            screen, (190, 175, 200),
            (0, y), (width - 1, y), 1
        )

    pygame.draw.rect(
        screen, (190, 175, 200),
        (0, 0, width, height), 1
    )

def draw_person(screen, people, number, x, y):
    image = pygame.transform.scale(
        people[number],
        (CELL, CELL)
    )

    screen.blit(image, (x, y))

def draw_controller(screen, controller, x, y):
    image = pygame.transform.scale(
        controller,
        (70, 70)
    )

    screen.blit(image, (x, y))