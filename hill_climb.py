from utils import *
import random
from queen import Queen

pygame.init()

window = pygame.display.set_mode((WIDTH, HEIGHT + 80))
pygame.display.set_caption("N-Queens Problem")
clock = pygame.time.Clock()

def random_board(n: int) -> list[int]:
    """
    Creates a list of random values between [0, n-1], representing the rows where a queen will be placed.
    Example: [1, 3, 0, 2]
        queen0 -> (0, 1)
        queen1 -> (1, 3)
        queen2 -> (2, 0)
        queen3 -> (3, 2)
    Therefore, we don't need a full 2D grid. This compact representation ensure:
     - each column has exactly one queen
     - a complete state, i.e. all the queens are placed on the table.

    Args:
        n (int): the number of queens
    Returns:
        list[int]: a list of random numbers, representing the rows where a queen was placed.
    """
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

def hill_climb(board: list[int]):
    """
    Performs one iteration of the steepest-ascent, aka hill climbing.
    The algorithm does an improvement on each iteration, moving one queen at a time, at a new row.
    # """
    # n ← length(board)
    # initial_conflicts ← conflicts(board)
    # best_board ← copy(board)
    # best_conflicts ← initial_conflicts

    # for col from 0 to n-1:
    #     for row from 0 to n-1:
    #         if row == board[col]:
    #             continue
    #         candidate ← copy(board)
    #         candidate[col] ← row
    #         conflict ← conflicts(candidate)
    #         if conflict < best_conflicts:
    #             best_conflicts ← conflict
    #             best_board ← candidate

    # if best_conflicts < initial_conflicts:
    #     return best_board
    # else:
    #     return board
    pass

def draw_board(board: list[int], info_text: str="") -> None:
    window.fill(WHITE_BLUE)
    
    # Draw chessboard
    for r in range(NUMBER_OF_QUEENS):
        for c in range(NUMBER_OF_QUEENS):
            color = WHITE if (r + c) % 2 == 0 else BLUE
            pygame.draw.rect(window, color, (c * SQUARE_SIZE, r * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    # Draw queens
    for col, row in enumerate(board):
        qn = Queen(col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2)
        window.blit(qn.image, qn.rect)

    # Draw text
    font = pygame.font.SysFont(None, 28)
    txt = font.render(f"Conflicts: {conflicts(board)} | {info_text}", True, BLACK)
    window.blit(txt, (20, HEIGHT + 20 // 1.5))

    pygame.display.flip()


if __name__ == "__main__":
    board = random_board(NUMBER_OF_QUEENS)
    running = True
    auto = False

    while running:
        clock.tick(FPS)

        # checking for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:           # if quit was triggered
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:         # if r was pressed, reset board
                    board = random_board(NUMBER_OF_QUEENS)
                elif event.key == pygame.K_a:
                    auto = not auto
                elif event.key == pygame.K_SPACE:
                    board = hill_climb(board)    
        if auto:
            new_board = hill_climb(board)
            if new_board == board:
                auto = False                        # stop when stuck
            else:
                board = new_board    
        draw_board(board, info_text="[SPACE] Step  [R] Reset  [A] Auto")
    
    pygame.quit()
