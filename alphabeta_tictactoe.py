import pygame
import time
from typing import List, Set, Optional, Tuple

# Config
FPS = 30
CELL = 100
MARGIN = 20
FONT_SIZE = 20

def ttt_winner(board: List[int]) -> Optional[int]:
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in wins:
        if board[a] != 0 and board[a] == board[b] == board[c]:
            return board[a]
    if all(x != 0 for x in board):
        return 0
    return None

def alphabeta(board: List[int], player: int, alpha: int, beta: int, visited: Set[int], pruned: Set[int]) -> int:
    """
    Alphabeta search with bookkeeping of visited/pruned child indices.
    visited and pruned are sets of child indices for visualization.
    """
    w = ttt_winner(board)
    if w is not None:
        if w == 1: return 1
        if w == -1: return -1
        return 0
    if player == 1:
        val = -2
        for i in range(9):
            if board[i] == 0:
                board[i] = player
                visited.add(i)
                res = alphabeta(board, -player, alpha, beta, visited, pruned)
                board[i] = 0
                val = max(val, res)
                alpha = max(alpha, val)
                if alpha >= beta:
                    # mark remaining siblings as pruned
                    for j in range(i + 1, 9):
                        if board[j] == 0:
                            pruned.add(j)
                    return val
        return val
    else:
        val = 2
        for i in range(9):
            if board[i] == 0:
                board[i] = player
                visited.add(i)
                res = alphabeta(board, -player, alpha, beta, visited, pruned)
                board[i] = 0
                val = min(val, res)
                beta = min(beta, val)
                if alpha >= beta:
                    for j in range(i + 1, 9):
                        if board[j] == 0:
                            pruned.add(j)
                    return val
        return val

def run_alphabeta_tictactoe():
    """
    Alpha-Beta Tic-Tac-Toe demo with visualization of visited/pruned moves.
    Controls: click to place (human), A toggle auto, R reset.
    """
    pygame.init()
    W = 3 * CELL + 2 * MARGIN
    H = 3 * CELL + 160
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption('Alpha-Beta Tic-Tac-Toe')
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, FONT_SIZE)

    board = [0] * 9
    human = 1
    ai = -1
    turn = 1
    auto = False
    last_visited: Set[int] = set()
    last_pruned: Set[int] = set()

    def draw_board():
        screen.fill((255, 255, 255))
        for r in range(3):
            for c in range(3):
                idx = r * 3 + c
                rect = pygame.Rect(MARGIN + c * CELL, MARGIN + r * CELL, CELL - 2, CELL - 2)
                pygame.draw.rect(screen, (230, 230, 230), rect)
                v = board[idx]
                if v == 1:
                    pygame.draw.line(screen, (0,0,0), rect.topleft + pygame.Vector2(10,10), rect.bottomright - pygame.Vector2(10,10), 4)
                    pygame.draw.line(screen, (0,0,0), rect.topright + pygame.Vector2(-10,10), rect.bottomleft + pygame.Vector2(10,-10), 4)
                elif v == -1:
                    pygame.draw.circle(screen, (0,0,0), rect.center, 28, 4)
                # visualize visited/pruned
                if idx in last_pruned:
                    pygame.draw.rect(screen, (255, 150, 150), rect, 6)
                elif idx in last_visited:
                    pygame.draw.rect(screen, (150, 255, 150), rect, 6)

        scr = ttt_winner(board)
        status = 'In progress' if scr is None else ('Draw' if scr == 0 else ('Human wins' if scr == 1 else 'AI wins'))
        screen.blit(font.render(f'Mode: Alpha-Beta - Turn: {"Human" if turn == 1 else "AI"}', True, (0,0,0)), (10, 3 * CELL + 30))
        screen.blit(font.render(f'Status: {status}', True, (0,0,0)), (10, 3 * CELL + 55))
        screen.blit(font.render('Controls: Click to place (Human). A toggle auto. R reset.', True, (0,0,0)), (10, 3 * CELL + 80))
        pygame.display.flip()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    auto = not auto
                elif event.key == pygame.K_r:
                    board[:] = [0] * 9
                    turn = 1
                    last_pruned.clear(); last_visited.clear()
            elif event.type == pygame.MOUSEBUTTONDOWN and turn == 1:
                mx, my = event.pos
                if MARGIN < mx < MARGIN + 3 * CELL and MARGIN < my < MARGIN + 3 * CELL:
                    c = (mx - MARGIN) // CELL
                    r = (my - MARGIN) // CELL
                    idx = r * 3 + c
                    if board[idx] == 0:
                        board[idx] = 1
                        turn = -1

        if turn == -1 and (auto or True):
            best_val = 2
            best_move = None
            global_visited: Set[int] = set()
            global_pruned: Set[int] = set()
            for i in range(9):
                if board[i] == 0:
                    board[i] = -1
                    visited: Set[int] = set(); pruned: Set[int] = set()
                    val = alphabeta(board, 1, -2, 2, visited, pruned)
                    board[i] = 0
                    global_visited |= visited
                    global_pruned |= pruned
                    if val < best_val:
                        best_val = val
                        best_move = i
            last_visited = global_visited
            last_pruned = global_pruned
            if best_move is not None:
                board[best_move] = -1
            turn = 1
            time.sleep(0.2)

        draw_board()
        clock.tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    run_alphabeta_tictactoe()