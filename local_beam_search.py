import pygame
import random
from utils import *
from queen import Queen

# ---------------- Config / Hyperparameters ----------------
BEAM_WIDTH = 4          # number of parallel states kept each generation
FPS = 30
RED = (255, 80, 80)     # local red color for highlighting attacks

# ---------------- Pygame setup ----------------
pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT + 80))
pygame.display.set_caption("N-Queens - Local Beam Search")
clock = pygame.time.Clock()

# ---------------- Helpers (same representation as other modules) ----------------
def random_board(n: int) -> list[int]:
    """Return a random board: list[col] = row for each column."""
    return [random.randint(0, n - 1) for _ in range(n)]

def conflicts(board: list[int]) -> int:
    """
    Computes the number of conflicts by checking if there are 2 qeens on the same row,
    or on the same diagonal - the difference between rows is the same as in columns.
    Args:
        board (list[int]): a list of random row positions.
    Return:
        (int): the total number of conflicts
    """
    # TODO: Implement conflict counting between queens
    pass

def attacking_pairs(board: list[int]) -> list[tuple[int,int]]:
    """
    Return a list of index pairs (i, j) of queens that attack each other.
    Each pair appears once with i < j.
    """
    # TODO: return a list containing all attacking pairs
    pass

# ---------------- Local Beam Search logic ----------------
def initialize_beam(k: int, n: int) -> list[list[int]]:
    """Create k random states (boards)."""
    return [random_board(n) for _ in range(k)]

def successors_of(board: list[int]) -> list[list[int]]:
    """Generate all boards that differ by moving one queen in one column."""
    # n ← length(board)
    # successors ← empty list
    # for col from 0 to n-1:
    #     for row from 0 to n-1:
    #         if row == board[col]:
    #             continue
    #         child ← copy(board)
    #         child[col] ← row
    #         append child to successors
    # return successors
    pass

def local_beam_step(beams: list[list[int]], k: int) -> tuple[list[list[int]], bool]:
    """
    One iteration of local beam search:
      - expand all successors of every beam state
      - select the k best states (lowest conflicts)
    Returns the new beam and whether an improvement ocurred (best conflict decreased).
    """
    # // beams: list of current states, k: beam width
    # all_candidates ← empty list
    # for each b in beams:
    #     append b to all_candidates                // keep current states
    #     append all successors_of(b) to all_candidates

    # // remove duplicates (use tuple(board) as key)
    # unique ← dict() // key: tuple(board) -> board
    # for c in all_candidates:
    #     unique[tuple(c)] ← c
    # candidates ← values(unique)

    # // rank by conflicts (ascending)
    # sort candidates by conflicts(candidate)

    # // select top-k as new beam
    # new_beams ← first k elements of candidates as lists

    # // improvement flag: did best conflict decrease?
    # old_best_conflicts ← conflicts(min(beams, key=conflicts))
    # new_best_conflicts ← conflicts(new_beams[0])
    # improved ← new_best_conflicts < old_best_conflicts

    # return new_beams, improved
    pass

# ---------------- Drawing ----------------
def draw_board(board: list[int], info_text: str = "") -> None:
    """Draws the chessboard and the given board (one board only), highlighting attacks."""
    window.fill(WHITE_BLUE)

    # draw squares
    for r in range(NUMBER_OF_QUEENS):
        for c in range(NUMBER_OF_QUEENS):
            color = WHITE if (r + c) % 2 == 0 else BLUE
            pygame.draw.rect(window, color, (c * SQUARE_SIZE, r * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    # compute attacking pairs and set of attacked indices
    pairs = attacking_pairs(board)
    attacked_indices = set()
    for i, j in pairs:
        attacked_indices.add(i)
        attacked_indices.add(j)

    # draw queens from board
    # first draw connecting red lines for each attacking pair (so lines go under the border)
    for i, j in pairs:
        x1 = i * SQUARE_SIZE + SQUARE_SIZE // 2
        y1 = board[i] * SQUARE_SIZE + SQUARE_SIZE // 2
        x2 = j * SQUARE_SIZE + SQUARE_SIZE // 2
        y2 = board[j] * SQUARE_SIZE + SQUARE_SIZE // 2
        pygame.draw.line(window, RED, (x1, y1), (x2, y2), 2)

    # then draw each queen image and, if attacked, a red rectangle border around it
    for col, row in enumerate(board):
        q = Queen(col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2)
        window.blit(q.image, q.rect)
        if col in attacked_indices:
            # draw a slightly inset rectangle so the border doesn't get clipped by image edges
            border_rect = q.rect.inflate(-8, -8)
            pygame.draw.rect(window, RED, border_rect, 3)

    # status text
    font = pygame.font.SysFont(None, 24)
    stats = font.render(info_text, True, BLACK)
    window.blit(stats, (20, HEIGHT + 20))

    pygame.display.flip()

# ---------------- Main loop ----------------
if __name__ == "__main__":
    beam = initialize_beam(BEAM_WIDTH, NUMBER_OF_QUEENS)
    generation = 0
    running = True
    auto = False

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:                # reset beams
                    beam = initialize_beam(BEAM_WIDTH, NUMBER_OF_QUEENS)
                    generation = 0
                elif event.key == pygame.K_a:              # toggle auto-run
                    auto = not auto
                elif event.key == pygame.K_SPACE:          # single step
                    beam, improved = local_beam_step(beam, BEAM_WIDTH)
                    generation += 1
                    if not improved:
                        auto = False                         # stop automatic if stuck

        if auto:
            beam, improved = local_beam_step(beam, BEAM_WIDTH)
            generation += 1
            if not improved or conflicts(min(beam, key=conflicts)) == 0:
                auto = False

        best_board = min(beam, key=conflicts)
        info = f"Beam: {BEAM_WIDTH}  Gen: {generation}  Conflicts: {conflicts(best_board)}  [SPACE] Step  [R] Reset  [A] Auto"
        draw_board(best_board, info_text=info)

    pygame.quit()