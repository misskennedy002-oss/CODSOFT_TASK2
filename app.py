
from flask import Flask, render_template, request, jsonify

from game_engine import (
    get_best_move,
    check_winner,
    get_winners,
    EMPTY
)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/move", methods=["POST"])
def computer_move():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request"}), 400

    board = data.get("board")
    difficulty = data.get("difficulty")
    human_symbol = data.get("human_symbol")

    # Validate board
    if not isinstance(board, list) or len(board) != 9:
        return jsonify({"error": "Invalid board"}), 400

    if any(cell not in (EMPTY, "X", "O") for cell in board):
        return jsonify({"error": "Invalid board values"}), 400

    # Validate difficulty
    if difficulty not in ("easy", "medium", "hard"):
        return jsonify({"error": "Invalid difficulty"}), 400

    # Validate player symbol
    if human_symbol not in ("X", "O"):
        return jsonify({"error": "Invalid player symbol"}), 400

    ai_symbol = "O" if human_symbol == "X" else "X"

    # Check that both players have not won
    if len(get_winners(board)) > 1:
        return jsonify({"error": "Invalid game state"}), 400

    # Check turn counts
    x_count = board.count("X")
    o_count = board.count("O")

    if human_symbol == "X":
        if x_count != o_count + 1:
            return jsonify({"error": "Invalid turn"}), 400

    else:
        # Empty board is allowed for the computer's first move.
        if x_count != o_count:
            return jsonify({"error": "Invalid turn"}), 400

    # Check whether game is already finished
    if check_winner(board) is not None:
        return jsonify({"error": "Game is already over"}), 400

    # Calculate AI move
    move = get_best_move(
        board,
        difficulty,
        ai_symbol,
        human_symbol
    )

    if move is None:
        return jsonify({"error": "No moves available"}), 400

    board[move] = ai_symbol

    winner = check_winner(board)

    return jsonify({
        "board": board,
        "ai_move": move,
        "winner": winner,
        "ai_symbol": ai_symbol,
        "human_symbol": human_symbol
    })


if __name__ == "__main__":
    app.run(debug=True)
