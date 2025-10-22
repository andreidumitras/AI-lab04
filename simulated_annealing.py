from utils import *
from queen import Queen
import random
import math

INITIAL_TEMPERATURE = 100
COOLING_RATE = 0.98

pygame.init()

window = pygame.display.set_mode((WIDTH + 50, HEIGHT + 80))
pygame.display.set_caption("N-Queens Problem")
clock = pygame.time.Clock()

def random_board(n: int) -> list[int]:
    """
    Creates a list of random values between [0, n-1], representing the rows where a queen will be placed.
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
    n = len(board)
    conflicts = 0
    for i in range(n):
        for j in range(i + 1, n):
            # verify if 2 queens are attacking each other on the same row
            # verify if 2 queens are attacking each other diagonally
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def new_random_move(board: list[int]) -> list[int]:
    n = len(board)
    new_col = random.randint(0, n - 1)
    new_row = random.randint(0, n - 1)

    new_board = board[:]
    new_board[new_col] = new_row

    return new_board

def simulated_annealing_step(board: list[int], Temp: float) -> tuple:
    initial_conflicts = conflicts(board)
    random_move = new_random_move(board)
    random_move_conflicts = conflicts(random_move)
    delta_E = random_move_conflicts - initial_conflicts

    if delta_E < 0:
        return random_move, random_move_conflicts, True         # better move accepted
    else:
        prob = math.exp(-delta_E / Temp) if Temp > 0 else 0
        if random.random() < prob:
            return random_move, random_move_conflicts, False    # worse move but accepted
        else:
            return board, initial_conflicts, None               # rejected
        
    
def draw_board(board, Temp, move_type):
    window.fill(WHITE)
    # Draw chessboard
    for r in range(NUMBER_OF_QUEENS):
        for c in range(NUMBER_OF_QUEENS):
            color = WHITE if (r + c) % 2 == 0 else BLUE
            pygame.draw.rect(window, color, (c * SQUARE_SIZE, r * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    # Draw queens
    for col, row in enumerate(board):
        factor = 2
        if move_type is False:
            factor = 4
        qn = Queen(col * SQUARE_SIZE + SQUARE_SIZE // factor, row * SQUARE_SIZE + SQUARE_SIZE // factor)
        window.blit(qn.image, qn.rect)

    # draw temperature bar
    bar_height = int((Temp / INITIAL_TEMPERATURE) * (HEIGHT - 40))
    pygame.draw.rect(window, BROWN, (WIDTH - 80, HEIGHT - 40 - bar_height, 30, bar_height))
    pygame.draw.rect(window, BLACK, (WIDTH - 80, 20, 30, HEIGHT - 2*50), 2)

    # display info
    font = pygame.font.SysFont(None, 28)
    text1 = font.render(f"Conflicts: {conflicts(board)}", True, BLACK)
    text2 = font.render(f"Temp: {Temp:.2f}", True, BLACK)
    window.blit(text1, (20, HEIGHT - 20 // 1.5))
    window.blit(text2, (WIDTH - 150, HEIGHT - 20 // 1.5))

    pygame.display.flip()

if __name__ == "__main__":
    board = random_board(NUMBER_OF_QUEENS)
    running = True
    auto = False
    Temp = INITIAL_TEMPERATURE

    while running:
        clock.tick(FPS)

        # checking for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:           # if quit was triggered
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:         # if r was pressed, reset board
                    board = random_board(NUMBER_OF_QUEENS)
                    Temp = INITIAL_TEMPERATURE
                elif event.key == pygame.K_a:
                    auto = not auto
                elif event.key == pygame.K_SPACE:
                    board, conflict, move_type = simulated_annealing_step(board, Temp)    
        move_type = None            
        if auto and Temp > 0.1:
            new_board, new_conflicts, move_type = simulated_annealing_step(board, Temp)
            board = new_board    
            Temp *= COOLING_RATE
        draw_board(board, Temp, move_type)
    
    pygame.quit()
