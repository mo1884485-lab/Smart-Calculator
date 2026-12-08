# Smart Calculator (Python & Tkinter)

A desktop calculator built with Python and `tkinter`, transitioning from command-line logic to a graphical user interface with clean separation between calculation logic and UI handling.

## Features

- Basic arithmetic operations: addition (`+`), subtraction (`-`), multiplication (`*`), and division (`/`)
- Decimal number support (`.`) with duplicate decimal point protection
- Safe error handling for division by zero and invalid inputs without crashing the app
- Clear (`C`) control and automatic screen reset after displaying results or errors
- Clean separation between calculation logic and GUI components

## Project Structure

```text
smart-calculator/
├── calculator_gui.py   # Tkinter GUI and calculation logic (or split into logic and UI modules)
└── README.md
