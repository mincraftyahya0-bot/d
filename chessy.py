import pygame
import chess
import chess.engine

pygame.init()

WIDTH, HEIGHT = 640, 640
SQ_SIZE = WIDTH // 8
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess vs Stockfish")

LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
HIGHLIGHT = (186, 202, 68)
MOVE_DOT = (100, 111, 64)

PIECE_SYMBOLS = {
    'P': '♙', 'N': '♘', 'B': '♗', 'R': '♖', 'Q': '♕', 'K': '♔',
    'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚'
}

font = pygame.font.SysFont("apple symbols", 64)
end_font = pygame.font.SysFont("arial", 36, bold=True)

engine_path = "/Users/yahya/Downloads/stockfish/stockfish-macos-universal"
engine = chess.engine.SimpleEngine.popen_uci(engine_path)
board = chess.Board()

selected_square = None
legal_targets = []
resigned = False
running = True
clock = pygame.time.Clock()

def draw_board():
    for row in range(8):
        for col in range(8):
            sq = chess.square(col, 7 - row)
            color = LIGHT if (row + col) % 2 == 0 else DARK
            if sq == selected_square:
                color = HIGHLIGHT
            pygame.draw.rect(screen, color, (col * SQ_SIZE, row * SQ_SIZE, SQ_SIZE, SQ_SIZE))

            if sq in legal_targets:
                center = (col * SQ_SIZE + SQ_SIZE // 2, row * SQ_SIZE + SQ_SIZE // 2)
                pygame.draw.circle(screen, MOVE_DOT, center, 12)

            piece = board.piece_at(sq)
            if piece:
                symbol = PIECE_SYMBOLS[piece.symbol()]
                text_color = (255, 255, 255) if piece.color == chess.WHITE else (20, 20, 20)
                shadow = font.render(symbol, True, (0, 0, 0))
                text = font.render(symbol, True, text_color)
                rect = text.get_rect(center=(col * SQ_SIZE + SQ_SIZE // 2, row * SQ_SIZE + SQ_SIZE // 2))
                if piece.color == chess.WHITE:
                    screen.blit(shadow, (rect.x + 2, rect.y + 2))
                screen.blit(text, rect)

def draw_game_over(message):
    overlay = pygame.Surface((WIDTH, 100))
    overlay.set_alpha(210)
    overlay.fill((30, 30, 30))
    screen.blit(overlay, (0, HEIGHT // 2 - 50))
    text = end_font.render(message, True, (255, 255, 255))
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(text, rect)

while running:
    draw_board()

    if resigned:
        draw_game_over("You Resigned - Stockfish Wins!")
    elif board.is_game_over():
        draw_game_over(f"Game Over: {board.result()}")

    pygame.display.flip()

    if not board.is_game_over() and not resigned and board.turn == chess.BLACK:
        pygame.event.pump()
        result = engine.play(board, chess.engine.Limit(time=0.4))
        board.push(result.move)
        selected_square = None
        legal_targets = []

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and not board.is_game_over():
                resigned = True

        elif event.type == pygame.MOUSEBUTTONDOWN and not board.is_game_over() and not resigned:
            if board.turn == chess.WHITE:
                x, y = pygame.mouse.get_pos()
                col = x // SQ_SIZE
                row = y // SQ_SIZE
                clicked_sq = chess.square(col, 7 - row)

                if selected_square is None:
                    piece = board.piece_at(clicked_sq)
                    if piece and piece.color == chess.WHITE:
                        selected_square = clicked_sq
                        legal_targets = [m.to_square for m in board.legal_moves if m.from_square == selected_square]
                else:
                    move = chess.Move(selected_square, clicked_sq)
                    if chess.Move(selected_square, clicked_sq, promotion=chess.QUEEN) in board.legal_moves:
                        move = chess.Move(selected_square, clicked_sq, promotion=chess.QUEEN)

                    if move in board.legal_moves:
                        board.push(move)
                        selected_square = None
                        legal_targets = []
                    else:
                        piece = board.piece_at(clicked_sq)
                        if piece and piece.color == chess.WHITE:
                            selected_square = clicked_sq
                            legal_targets = [m.to_square for m in board.legal_moves if m.from_square == selected_square]
                        else:
                            selected_square = None
                            legal_targets = []

    clock.tick(30)

engine.quit()
pygame.quit()