
const cells = document.querySelectorAll(".cell");

const statusText = document.getElementById("status");

const restartButton = document.getElementById("restart");

const difficultySelect = document.getElementById("difficulty");

const symbolButtons = document.querySelectorAll(".symbol-btn");

const symbolInfo = document.getElementById("symbol-info");


let board = ["", "", "", "", "", "", "", "", ""];

let humanSymbol = "X";
let aiSymbol = "O";

let gameOver = false;
let computerThinking = false;


// Update the board display

function renderBoard() {

    cells.forEach((cell, index) => {

        cell.textContent = board[index];

        cell.style.color =
            board[index] === "X" ? "#70a0ff" : "#f0b45a";

        cell.disabled =
            board[index] !== "" ||
            gameOver ||
            computerThinking;

        cell.setAttribute(
            "aria-label",
            `Cell ${index + 1}: ${board[index] || "empty"}`
        );

    });

    symbolButtons.forEach(button => {
        button.disabled = computerThinking;
    });

    difficultySelect.disabled = computerThinking;

    restartButton.disabled = computerThinking;

}


// Update player symbols

function updateSymbols() {

    aiSymbol = humanSymbol === "X" ? "O" : "X";

    symbolInfo.textContent =
        `You: ${humanSymbol} | Computer: ${aiSymbol}`;

    symbolButtons.forEach(button => {

        const selected =
            button.dataset.symbol === humanSymbol;

        button.classList.toggle("active", selected);

        button.setAttribute(
            "aria-pressed",
            selected
        );

    });

}


// Check the winner

function getWinner(currentBoard) {

    const combinations = [

        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],

        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],

        [0, 4, 8],
        [2, 4, 6]

    ];

    for (const [a, b, c] of combinations) {

        if (
            currentBoard[a] !== "" &&
            currentBoard[a] === currentBoard[b] &&
            currentBoard[a] === currentBoard[c]
        ) {

            return currentBoard[a];

        }

    }

    if (currentBoard.every(cell => cell !== "")) {
        return "Draw";
    }

    return null;

}


// Display the game result

function checkGameStatus(winner) {

    if (winner === humanSymbol) {

        statusText.textContent = "You won!";
        gameOver = true;

    }

    else if (winner === aiSymbol) {

        statusText.textContent = "Computer won!";
        gameOver = true;

    }

    else if (winner === "Draw") {

        statusText.textContent = "It's a draw!";
        gameOver = true;

    }

    return gameOver;

}


// Send request to Flask for computer move

async function computerMove() {

    computerThinking = true;

    statusText.textContent = "Computer is thinking...";

    renderBoard();

    try {

        const response = await fetch("/api/move", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                board: board,

                difficulty: difficultySelect.value,

                human_symbol: humanSymbol

            })

        });


        const data = await response.json();

        if (!response.ok) {

            throw new Error(
                data.error || "Something went wrong"
            );

        }


        board = data.board;

        computerThinking = false;


        if (checkGameStatus(data.winner)) {

            renderBoard();
            return;

        }


        statusText.textContent =
            `Your turn (${humanSymbol})`;

        renderBoard();

    }

    catch (error) {

        computerThinking = false;

        gameOver = true;

        statusText.textContent =
            "Error: " + error.message;

        renderBoard();

    }

}


// Handle human move

async function playerMove(index) {

    if (
        gameOver ||
        computerThinking ||
        board[index] !== ""
    ) {

        return;

    }


    board[index] = humanSymbol;

    renderBoard();


    if (checkGameStatus(getWinner(board))) {

        renderBoard();
        return;

    }


    await computerMove();

}


// Start a new game

function restartGame() {

    board = ["", "", "", "", "", "", "", "", ""];

    gameOver = false;

    computerThinking = false;

    updateSymbols();

    renderBoard();


    if (humanSymbol === "O") {

        statusText.textContent = "Computer starts!";

        computerMove();

    }

    else {

        statusText.textContent = "Your turn (X)";

    }

}


// Handle symbol selection

symbolButtons.forEach(button => {

    button.addEventListener("click", () => {

        humanSymbol = button.dataset.symbol;

        restartGame();

    });

});


// Handle difficulty changes

difficultySelect.addEventListener("change", () => {

    restartGame();

});


// Handle board clicks

cells.forEach((cell, index) => {

    cell.addEventListener("click", () => {

        playerMove(index);

    });

});


// New Game button

restartButton.addEventListener("click", restartGame);


// Initialize game

updateSymbols();

restartGame();
