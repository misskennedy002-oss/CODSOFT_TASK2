# TicTacToe AI

A web-based Tic-Tac-Toe game where you can play against an AI opponent powered by the **Minimax algorithm** and **Alpha-Beta Pruning**.

## Features

- Play Tic-Tac-Toe against an AI opponent.
- Choose your symbol: X or O.
- Select from three difficulty levels:
  - **Easy:** AI makes random moves.
  - **Medium:** AI uses depth-limited Minimax.
  - **Hard:** AI uses Minimax with Alpha-Beta Pruning.
- Automatic turn management.
- Restart the game whenever you want.
- Minimal and responsive dark-themed interface.

## Technologies Used

- **Python** – Backend programming.
- **Flask** – Web framework.
- **HTML** – Page structure.
- **CSS** – Styling and layout.
- **JavaScript** – Frontend interaction and game updates.
- **Minimax Algorithm** – AI decision-making.
- **Alpha-Beta Pruning** – Optimizes the Minimax search.

## Project Structure

```text
TicTacToe_AI/
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── script.js
│
├── app.py
├── game_engine.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git https://github.com/misskennedy002-oss/CODSOFT_TASK2.git
```

### 2. Navigate to the Project Folder

```bash
cd TicTacToe_AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How the AI Works

The AI uses the **Minimax algorithm** to evaluate possible moves and choose a suitable move.

- In Easy mode, the AI selects a random available move.
- In Medium mode, the AI searches possible moves to a limited depth.
- In Hard mode, the AI uses Minimax with Alpha-Beta Pruning to search more efficiently.

Alpha-Beta Pruning reduces unnecessary searches by skipping branches that cannot affect the final decision.

## Future Scope

The project can be extended with features such as score tracking, player statistics, and additional game modes.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.