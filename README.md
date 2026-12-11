# Tic-Tac-Toe

A two-player Tic-Tac-Toe web game. The Flask (Python) backend handles the game logic and the HTML, CSS and JavaScript frontend handles the interface.

## Features
- Two-player game on one device
- Server-side move validation and win/draw detection
- Winning line highlighted
- Scoreboard for X, O and draws
- New round and reset-scores buttons
- Responsive layout

## Tech Stack
- Python 3, Flask
- HTML5, CSS3, JavaScript (Fetch API)

## Project Structure
```text
tic-tac-toe/
├── app.py
├── requirements.txt
├── templates/index.html
└── static/
    ├── style.css
    └── script.js
```

## How to Run
```bash
git clone <your-repo-url>
cd tic-tac-toe
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | /api/state | Get the current game state |
| POST | /api/move | Make a move with `{"index": 0-8}` |
| POST | /api/reset | Start a new round (`{"scores": true}` also resets scores) |

## Future Improvements
- Play against the computer (minimax AI)
- Per-user game sessions
- Online multiplayer
- Unit tests with pytest

## What I Learned
- Building a REST API with Flask
- Connecting a JavaScript frontend to a Python backend
- Managing game state and validating input on the server
