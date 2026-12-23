# Python-Mini-Projects
Python Mini-Projects | Beginner collection including a calculator, odd/iff game, and rock-paper-scissors

A collection of beginner Python command-line programs I built while learning Python fundamentals—covering input handling, dictionaries, conditionals, `random`, and basic math operations.

## Projects Included

### 1. Stone-Paper-Scissors Game (`rock_paper_scissors.py`)
A CLI game against the computer using number mapping to evaluate moves.
- **How it works:** Maps `'r'` (Rock) = `1`, `'p'` (Paper) = `0`, and `'s'` (Scissors) = `-1`. Uses `random.choice()` for the computer's move and a reverse dictionary to display choices as words.
- **Concepts used:** Dictionaries, `random`, string formatting (`.center()`, `.lower()`), `if / elif / else`.

### 2. Odd-Even Game (`odd_even_game.py`)
A quick number-guessing game against the computer.
- **How it works:** The player picks **Odd** or **Even** and enters a digit from `1` to `9`. The computer picks a random digit, adds both numbers together, and checks whether the sum is odd or even using modulo (`% 2`) to decide the winner.
- **Concepts used:** `random.choice()`, arithmetic operators (`+`, `%`), input handling (`.strip().capitalize()`), conditionals.

### 3. Multi-Operation Calculator (`calculator.py`)
A menu-driven command-line calculator supporting **8–10 operations**.
- **How it works:** Takes user input for the numbers and chosen operation, then computes and displays the result.
- **Concepts used:** User input/type conversion, arithmetic logic, conditional branching.

## How to Run

Make sure you have Python 3 installed, then clone the repo and run any script from your terminal:

```bash
git clone [https://github.com/23shubhamj-source/python-mini-projects.git](https://github.com/23shubhamj-source/python-mini-projects.git)
cd python-mini-projects

python rock_paper_scissors.py
python odd_even_game.py
python calculator.py
