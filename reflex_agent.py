import pygame
import random
import time

# Config
FPS = 30
CELL = 100
MARGIN = 20
FONT_SIZE = 20

def center_rect(x, y, w, h):
    return pygame.Rect(x - w // 2, y - h // 2, w, h)

def run_reflex_vacuum(grid_size: int = 3):
    """
    Simple reflex vacuum demo (3x3 by default).
    Controls: SPACE step, A toggle auto, R reset, close window to exit.
    """
    pygame.init()
    n = grid_size
    W = n * CELL + 2 * MARGIN
    H = n * CELL + 120
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption('Reflex Vacuum Agent')
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, FONT_SIZE)

    # World: 0 clean, 1 dirty
    world = [[random.choice([0, 1]) for _ in range(n)] for __ in range(n)]
    agent = [0, 0]
    auto = False

    def percept(r, c):
        return world[r][c]

    def step_once():
        r, c = agent
        if percept(r, c) == 1:
            world[r][c] = 0  # suck
            return 'Suck'
        # simple reflex rule set
        if c == 0:
            agent[1] += 1
            return 'Right'
        elif r == 0 and c == n - 1:
            agent[0] += 1
            return 'Down'
        else:
            act = random.choice(['Left', 'Right', 'Down', 'Up'])
            if act == 'Left' and c > 0:
                agent[1] -= 1
            if act == 'Right' and c < n - 1:
                agent[1] += 1
            if act == 'Up' and r > 0:
                agent[0] -= 1
            if act == 'Down' and r < n - 1:
                agent[0] += 1
            return act

    running = True
    last_action = ''
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    last_action = step_once()
                elif event.key == pygame.K_a:
                    auto = not auto
                elif event.key == pygame.K_r:
                    world = [[random.choice([0, 1]) for _ in range(n)] for __ in range(n)]
                    agent[:] = [0, 0]
        if auto:
            last_action = step_once()
            time.sleep(0.25)

        screen.fill((255, 255, 255))
        # draw grid
        for i in range(n):
            for j in range(n):
                rect = pygame.Rect(MARGIN + j * CELL, MARGIN + i * CELL, CELL - 2, CELL - 2)
                color = (200, 150, 100) if world[i][j] == 1 else (230, 230, 230)
                pygame.draw.rect(screen, color, rect)
                if [i, j] == agent:
                    pygame.draw.rect(screen, (100, 150, 255), rect.inflate(-20, -20))
        # UI text
        lines = [
            f'Reflex Vacuum ({n}x{n})',
            f'Agent position: {tuple(agent)}',
            f'Last action: {last_action}',
            '',
            'Controls: SPACE step, A toggle auto, R reset, close window to exit'
        ]
        for idx, l in enumerate(lines):
            screen.blit(font.render(l, True, (0, 0, 0)), (10, n * CELL + 30 + idx * 22))

        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    run_reflex_vacuum()