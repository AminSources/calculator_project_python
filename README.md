# Python Calculator

A simple desktop calculator built with **Python** and **Tkinter**. It provides a small graphical interface for entering and evaluating arithmetic expressions.

<img width="228" height="339" alt="Screenshot 2026-12-21 012915" src="https://github.com/user-attachments/assets/5c1b7b48-3992-44ac-90d4-85f91b733ec7" />

## Features

- Graphical user interface built with Tkinter.
- Basic arithmetic operations: addition, subtraction, multiplication, and division.
- A button-based keypad for entering numbers and operators.
- `=` button to evaluate the current expression.
- `⬅️` button to delete the last character.
- Displays `ERROR` when an expression cannot be evaluated.
- GitHub button linking to the developer's GitHub profile.

## Requirements

- Python 3
- Tkinter (included with most standard Python installations; on some Linux distributions it may need to be installed separately).

No third-party Python packages are required.

## Run the project

1. Clone the repository:

   ```bash
   git clone https://github.com/AminSources/calculator_project_python.git
   ```

2. Open the project directory:

   ```bash
   cd calculator_project_python
   ```

3. Run the application:

   ```bash
   python calculator.py
   ```

   On systems where Python 3 is invoked with `python3`:

   ```bash
   python3 calculator.py
   ```

## Usage

1. Launch the application.
2. Enter an arithmetic expression using the on-screen buttons.
3. Press `=` to calculate the result.
4. Press `⬅️` to remove the last character.

## Project structure

```text
calculator_project_python/
└── calculator.py
```

## Notes

This is a small educational project demonstrating how to create a desktop GUI with Python and Tkinter.

**Safety:** The current implementation evaluates expressions using Python's `eval()`. Do not modify the application to evaluate expressions from untrusted sources or use it as a secure calculator for arbitrary user input.

## Author

**AminSources**

- GitHub: [@AminSources](https://github.com/AminSources)
- Repository: [calculator_project_python](https://github.com/AminSources/calculator_project_python)
