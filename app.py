from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def new_game(scores=None):
    return {
        "board": [""] * 9,
        "turn": "X",
        "winner": None,
        "line": [],
        "scores": scores or {"X": 0, "O": 0, "Draws": 0},
    }


game = new_game()


def check_winner(board):
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], [a, b, c]
    if all(board):
        return "Draw", []
    return None, []


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state", methods=["GET"])
def get_state():
    return jsonify(game)


@app.route("/api/move", methods=["POST"])
def make_move():
    data = request.get_json(silent=True) or {}
    index = data.get("index")

    if not isinstance(index, int) or not 0 <= index <= 8:
        return jsonify({"error": "Invalid cell."}), 400
    if game["winner"]:
        return jsonify({"error": "Game is over. Start a new round."}), 400
    if game["board"][index]:
        return jsonify({"error": "Cell already taken."}), 400

    game["board"][index] = game["turn"]
    winner, line = check_winner(game["board"])

    if winner:
        game["winner"] = winner
        game["line"] = line
        key = "Draws" if winner == "Draw" else winner
        game["scores"][key] += 1
    else:
        game["turn"] = "O" if game["turn"] == "X" else "X"

    return jsonify(game)


@app.route("/api/reset", methods=["POST"])
def reset():
    global game
    data = request.get_json(silent=True) or {}
    scores = None if data.get("scores") else game["scores"]
    game = new_game(scores)
    return jsonify(game)


if __name__ == "__main__":
    app.run(debug=True)