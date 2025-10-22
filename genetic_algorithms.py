import math
import pygame
import random
from typing import List, Tuple
from utils import *
from queen import Queen

# ---------------- GA Hyperparameters ----------------
POPULATION_SIZE = 30
TOURNAMENT_SIZE = 3
MUTATION_RATE = 0.12
ELITE_SIZE = 2       # keep top ELITE_SIZE individuals each generation
FPS_LOCAL = FPS      # from utils

# highlight color for attacks
RED = (255, 80, 80)

# ---------------- Layout constants (fixed window, right-side panel) ----------------
PANEL_WIDTH = 320                 # width of the right-side thumbnails panel (fixed)
INFO_HEIGHT = 56                  # bottom info row
WINDOW_WIDTH = WIDTH + PANEL_WIDTH
WINDOW_HEIGHT = HEIGHT + INFO_HEIGHT

PADDING = 8
THUMB_MARGIN = 8

# ---------------- Pygame setup ----------------
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("N-Queens - Genetic Algorithm (parallel view, right panel)")
clock = pygame.time.Clock()

# ---------------- Helpers (board representation & attacks) ----------------
def random_board(n: int) -> List[int]:
    return [random.randint(0, n - 1) for _ in range(n)]

def conflicts(board: List[int]) -> int:
    # TODO: Implement conflict counting between queens
    # n ← length(board)
    # count ← 0
    # for i from 0 to n-1:
    #     for j from i+1 to n-1:
    #         same_row ← (board[i] == board[j])
    #         same_diagonal ← (abs(board[i] - board[j]) == abs(i - j))
    #         if same_row or same_diagonal:
    #             count ← count + 1
    # return count
    pass

def attacking_pairs(board: List[int]) -> List[Tuple[int, int]]:
    # TODO: return a list containing all attacking pairs
    pass

# ---------------- Genetic operators ----------------
def initialize_population(pop_size: int, n: int) -> List[List[int]]:
    return [random_board(n) for _ in range(pop_size)]

def tournament_selection(population: List[List[int]], k: int) -> List[int]:
    # parent selection
    # TODO: Pick best among random k individuals
    # contenders ← random sample of k individuals from population
    # best ← individual with fewest conflicts among contenders
    # return best
    pass

def single_point_crossover(parent1: List[int], parent2: List[int]) -> Tuple[List[int], List[int]]:
    # how genetic information combines
    # n ← length of parent1
    # point ← random integer between 1 and n-1
    # child1 ← parent1[0:point] + parent2[point:]
    # child2 ← parent2[0:point] + parent1[point:]
    # return (child1, child2)
    pass

def mutate(board: List[int], mutation_rate: float) -> None:
    # create random change to maintain diversity
    # for each column in board:
    #     if random() < mutation_rate:
    #         board[column] ← random integer between 0 and n-1
    pass

def evolve_population(population: List[List[int]],
                      pop_size: int,
                      tournament_k: int,
                      mutation_rate: float,
                      elite_size: int) -> Tuple[List[List[int]], bool]:
    # ranked ← sort population by conflicts (ascending)
    # new_population ← copy top elite_size from ranked

    # while size of new_population < pop_size:
    #     parent1 ← tournament_selection(population, tournament_k)
    #     parent2 ← tournament_selection(population, tournament_k)
    #     (child1, child2) ← single_point_crossover(parent1, parent2)
    #     mutate(child1, mutation_rate)
    #     mutate(child2, mutation_rate)
    #     add child1, child2 to new_population (until full)

    # return new_population
    pass

# ---------------- Thumbnail resources ----------------
try:
    base_queen_img = pygame.image.load("images/queen.png").convert_alpha()
except Exception:
    base_queen_img = None

def compute_thumbnail_size(panel_width: int):
    """
    Determine thumbnail cell size so that a thumbnail board fits inside panel_width
    with some padding. Returns thumb_cell, thumb_w, thumb_h.
    """
    # we want the thumbnail board width to be at most panel_width - margins
    available = panel_width - 2 * PADDING
    # choose thumb_cell so NUMBER_OF_QUEENS * thumb_cell <= available
    thumb_cell = max(12, available // NUMBER_OF_QUEENS)
    thumb_w = thumb_cell * NUMBER_OF_QUEENS
    thumb_h = thumb_w
    return thumb_cell, thumb_w, thumb_h

thumb_cell, thumb_w, thumb_h = compute_thumbnail_size(PANEL_WIDTH)

# ---------------- Drawing helpers ----------------
def draw_main_board(surface: pygame.Surface, board: List[int]) -> None:
    """Draw large board at left (uses WIDTH x HEIGHT area)."""
    # board background
    for r in range(NUMBER_OF_QUEENS):
        for c in range(NUMBER_OF_QUEENS):
            color = WHITE if (r + c) % 2 == 0 else BLUE
            pygame.draw.rect(surface, color, (c * SQUARE_SIZE, r * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    pairs = attacking_pairs(board)
    attacked = set(i for a, b in pairs for i in (a, b))

    # draw attack lines
    for i, j in pairs:
        x1 = i * SQUARE_SIZE + SQUARE_SIZE // 2
        y1 = board[i] * SQUARE_SIZE + SQUARE_SIZE // 2
        x2 = j * SQUARE_SIZE + SQUARE_SIZE // 2
        y2 = board[j] * SQUARE_SIZE + SQUARE_SIZE // 2
        pygame.draw.line(surface, RED, (x1, y1), (x2, y2), 3)

    # draw queens and red border if attacked
    for col, row in enumerate(board):
        q = Queen(col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2)
        surface.blit(q.image, q.rect)
        if col in attacked:
            pygame.draw.rect(surface, RED, q.rect.inflate(-8, -8), 4)

def draw_thumbnail(surface: pygame.Surface, board: List[int], top_left: Tuple[int, int]) -> None:
    x0, y0 = top_left
    bg = pygame.Rect(x0, y0, thumb_w, thumb_h)
    pygame.draw.rect(surface, LIGHT_GRAY, bg)

    # squares
    for r in range(NUMBER_OF_QUEENS):
        for c in range(NUMBER_OF_QUEENS):
            color = WHITE if (r + c) % 2 == 0 else BLUE
            rect = pygame.Rect(x0 + c * thumb_cell, y0 + r * thumb_cell, thumb_cell, thumb_cell)
            pygame.draw.rect(surface, color, rect)

    pairs = attacking_pairs(board)
    attacked = set(i for a, b in pairs for i in (a, b))

    # attack lines scaled
    for i, j in pairs:
        x1 = x0 + i * thumb_cell + thumb_cell // 2
        y1 = y0 + board[i] * thumb_cell + thumb_cell // 2
        x2 = x0 + j * thumb_cell + thumb_cell // 2
        y2 = y0 + board[j] * thumb_cell + thumb_cell // 2
        pygame.draw.line(surface, RED, (x1, y1), (x2, y2), 2)

    # queens (scaled image or circle)
    for col, row in enumerate(board):
        cx = x0 + col * thumb_cell + thumb_cell // 2
        cy = y0 + row * thumb_cell + thumb_cell // 2
        if base_queen_img:
            q_img = pygame.transform.smoothscale(base_queen_img, (thumb_cell - 4, thumb_cell - 4))
            q_rect = q_img.get_rect(center=(cx, cy))
            surface.blit(q_img, q_rect)
            if col in attacked:
                pygame.draw.rect(surface, RED, q_rect.inflate(-3, -3), 2)
        else:
            pygame.draw.circle(surface, BLUE, (cx, cy), thumb_cell // 3)
            if col in attacked:
                rrect = pygame.Rect(cx - thumb_cell//2 + 2, cy - thumb_cell//2 + 2, thumb_cell - 4, thumb_cell - 4)
                pygame.draw.rect(surface, RED, rrect, 2)

# ---------------- Population panel with vertical scroll ----------------
# clamp scroll_y inside main loop using returned max_scroll
global scroll_y
scroll_y = 0
SCROLL_SPEED = 40

def draw_population_panel(surface: pygame.Surface, population: List[List[int]], scroll_offset: int) -> int:
    """
    Draw the right-side panel containing stacked thumbnails.
    Returns the computed max_scroll (used to clamp scroll_y).
    """
    panel_x = WIDTH
    panel_y = 0
    panel_rect = pygame.Rect(panel_x, panel_y, PANEL_WIDTH, HEIGHT)
    pygame.draw.rect(surface, LIGHT_GRAY, panel_rect)

    # compute total height needed for all thumbnails
    total_thumb_h = len(population) * (thumb_h + THUMB_MARGIN) + THUMB_MARGIN
    # starting y inside panel (allow small top padding)
    y = panel_y + THUMB_MARGIN - scroll_offset

    for idx, individual in enumerate(population):
        x = panel_x + PADDING
        draw_thumbnail(surface, individual, (x, y))
        y += thumb_h + THUMB_MARGIN

    # draw a vertical separator between main area and panel
    pygame.draw.line(surface, DARK_GRAY, (WIDTH - 1, 0), (WIDTH - 1, HEIGHT), 2)

    # draw scrollbar if content exceeds panel height
    panel_inner_h = HEIGHT
    max_scroll = max(0, total_thumb_h - panel_inner_h)
    if total_thumb_h > 0 and max_scroll > 0:
        # scrollbar rectangle
        bar_x = panel_x + PANEL_WIDTH - 12
        bar_h = max(16, int(panel_inner_h * (panel_inner_h / total_thumb_h)))
        # compute position proportional to scroll_offset
        bar_y = panel_y + int((scroll_offset / max_scroll) * (panel_inner_h - bar_h))
        pygame.draw.rect(surface, WHITE, (bar_x, panel_y + 4, 8, panel_inner_h - 8))
        pygame.draw.rect(surface, DARK_GRAY, (bar_x, bar_y, 8, bar_h))
    return max_scroll

# ---------------- Main draw (left board + right panel + bottom info) ----------------
def draw_ui(population: List[List[int]], generation: int, scroll_offset: int) -> None:
    window.fill(WHITE_BLUE)

    best = min(population, key=conflicts)
    draw_main_board(window, best)
    max_scroll = draw_population_panel(window, population, scroll_offset)

    # info area at bottom spanning full width
    font = pygame.font.SysFont(None, 22)
    best_conf = conflicts(best)
    info_text = f"Gen: {generation}  Pop: {len(population)}  Best conflicts: {best_conf}  [SPACE] Step  [R] Reset  [A] Auto  Wheel/Up/Down to scroll"
    txt = font.render(info_text, True, BLACK)
    window.blit(txt, (16, HEIGHT + 12))

    pygame.display.flip()
    return max_scroll

# ---------------- Main loop ----------------
if __name__ == "__main__":
    population = initialize_population(POPULATION_SIZE, NUMBER_OF_QUEENS)
    generation = 0
    running = True
    auto = False

    # clamp scroll_y inside main loop using returned max_scroll
    # global scroll_y

    while running:
        clock.tick(FPS_LOCAL)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEWHEEL:
                # mouse wheel: up -> event.y > 0
                scroll_y = max(0, scroll_y - event.y * SCROLL_SPEED)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    population = initialize_population(POPULATION_SIZE, NUMBER_OF_QUEENS)
                    generation = 0
                    scroll_y = 0
                elif event.key == pygame.K_a:
                    auto = not auto
                elif event.key == pygame.K_SPACE:
                    population, improved = evolve_population(population, POPULATION_SIZE, TOURNAMENT_SIZE, MUTATION_RATE, ELITE_SIZE)
                    generation += 1
                    if not improved:
                        auto = False
                elif event.key == pygame.K_UP:
                    scroll_y = max(0, scroll_y - SCROLL_SPEED)
                elif event.key == pygame.K_DOWN:
                    scroll_y = scroll_y + SCROLL_SPEED
                elif event.key == pygame.K_PAGEUP:
                    scroll_y = max(0, scroll_y - (HEIGHT // 2))
                elif event.key == pygame.K_PAGEDOWN:
                    scroll_y = scroll_y + (HEIGHT // 2)
                elif event.key == pygame.K_PLUS or event.key == pygame.K_KP_PLUS:
                    POPULATION_SIZE = min(200, POPULATION_SIZE + 2)
                    population = initialize_population(POPULATION_SIZE, NUMBER_OF_QUEENS)
                    generation = 0
                    scroll_y = 0
                elif event.key == pygame.K_MINUS or event.key == pygame.K_KP_MINUS:
                    POPULATION_SIZE = max(4, POPULATION_SIZE - 2)
                    population = initialize_population(POPULATION_SIZE, NUMBER_OF_QUEENS)
                    generation = 0
                    scroll_y = 0

        if auto:
            population, improved = evolve_population(population, POPULATION_SIZE, TOURNAMENT_SIZE, MUTATION_RATE, ELITE_SIZE)
            generation += 1
            best_conflicts = conflicts(min(population, key=conflicts))
            if not improved or best_conflicts == 0:
                auto = False

        max_scroll = draw_ui(population, generation, scroll_y)
        # clamp scroll_y
        if max_scroll is not None:
            scroll_y = min(max_scroll, max(0, scroll_y))

    pygame.quit()