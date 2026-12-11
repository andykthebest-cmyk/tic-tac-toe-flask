const boardEl = document.getElementById("board");
const statusEl = document.getElementById("status");
const scoreX = document.getElementById("score-x");
const scoreO = document.getElementById("score-o");
const scoreDraws = document.getElementById("score-draws");

async function api(url, method = "GET", body = null) {
  const options = { method, headers: { "Content-Type": "application/json" } };
  if (body) options.body = JSON.stringify(body);
  const response = await fetch(url, options);
  return response.json();
}

function render(game) {
  boardEl.innerHTML = "";

  game.board.forEach((value, index) => {
    const cell = document.createElement("button");
    cell.className = "cell";
    if (value) cell.classList.add(value.toLowerCase());
    if (game.line.includes(index)) cell.classList.add("win");
    cell.textContent = value;
    cell.disabled = Boolean(value) || Boolean(game.winner);
    cell.addEventListener("click", () => handleMove(index));
    boardEl.appendChild(cell);
  });

  scoreX.textContent = game.scores.X;
  scoreO.textContent = game.scores.O;
  scoreDraws.textContent = game.scores.Draws;

  if (game.winner === "Draw") {
    statusEl.textContent = "It's a draw!";
  } else if (game.winner) {
    statusEl.textContent = `Player ${game.winner} wins!`;
  } else {
    statusEl.textContent = `Player ${game.turn}'s turn`;
  }
}

async function handleMove(index) {
  const result = await api("/api/move", "POST", { index });
  if (result.error) {
    statusEl.textContent = result.error;
    return;
  }
  render(result);
}

document.getElementById("new-round").addEventListener("click", async () => {
  render(await api("/api/reset", "POST", {}));
});

document.getElementById("reset-all").addEventListener("click", async () => {
  render(await api("/api/reset", "POST", { scores: true }));
});

(async function init() {
  render(await api("/api/state"));
})();