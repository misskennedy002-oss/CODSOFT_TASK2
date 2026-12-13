
import random

EMPTY = ""

WINNING_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]


def get_winners(board):
    winners = set()

    for a, b, c in WINNING_COMBINATIONS:
        if board[a] == board[b] == board[c] != EMPTY:
            winners.add(board[a])

    return winners


def check_winner(board):
    winners = get_winners(board)

    if winners:
        return next(iter(winners))

    if EMPTY not in board:
        return "Draw"

    return None


def get_available_moves(board):
    return [
        index for index in range(9)
        if board[index] == EMPTY
    ]


def evaluate(board, ai_symbol, human_symbol, depth):
    winner = check_winner(board)

    if winner == ai_symbol:
        return 10 - depth

    if winner == human_symbol:
        return depth - 10

    return 0


def heuristic(board, ai_symbol, human_symbol):
    score = 0

    for a, b, c in WINNING_COMBINATIONS:

        line = [board[a], board[b], board[c]]

        if human_symbol not in line:
            score += line.count(ai_symbol) ** 2

        if ai_symbol not in line:
            score -= line.count(human_symbol) ** 2

    return score


def minimax(
    board,
    depth,
    alpha,
    beta,
    maximizing,
    ai_symbol,
    human_symbol,
    max_depth
):

    winner = check_winner(board)

    if winner is not None:
        return evaluate(
            board, ai_symbol, human_symbol, depth
        )

    if depth >= max_depth:
        return heuristic(
            board, ai_symbol, human_symbol
        )

    if maximizing:

        best_score = float("-inf")

        for move in get_available_moves(board):

            board[move] = ai_symbol

            score = minimax(
                board,
                depth + 1,
                alpha,
                beta,
                False,
                ai_symbol,
                human_symbol,
                max_depth
            )

            board[move] = EMPTY

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score

    else:

        best_score = float("inf")

        for move in get_available_moves(board):

            board[move] = human_symbol

            score = minimax(
                board,
                depth + 1,
                alpha,
                beta,
                True,
                ai_symbol,
                human_symbol,
                max_depth
            )

            board[move] = EMPTY

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def get_best_move(
    board,
    difficulty,
    ai_symbol,
    human_symbol
):

    available_moves = get_available_moves(board)

    if not available_moves:
        return None

    # Easy: Random move
    if difficulty == "easy":
        return random.choice(available_moves)

    # Medium: Limited search
    if difficulty == "medium":
        max_depth = 3

    # Hard: Full search
    else:
        max_depth = 9

    best_score = float("-inf")
    best_move = None

    for move in available_moves:

        board[move] = ai_symbol

        score = minimax(
            board,
            0,
            float("-inf"),
            float("inf"),
            False,
            ai_symbol,
            human_symbol,
            max_depth
        )

        board[move] = EMPTY

        if score > best_score:
            best_score = score
            best_move = move

    return best_move
