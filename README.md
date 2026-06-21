# Terminal Typing Test

A real-time typing test for the terminal, built with Python's `curses`. Live
WPM, accuracy, and progress as you type, with color feedback on every
character — green for correct, red for mistakes, a highlighted cursor on the
character you're on.

Pure standard library — no external dependencies.

## Features

- **Four modes:** Easy (common short words), Medium (longer vocabulary),
  Hard (complex words), and Quotes (famous quotes)
- **Live stats** while typing: WPM, accuracy, elapsed time, progress
- **Per-character coloring** with a moving cursor highlight
- **3-2-1 countdown** before each run (the timer starts on your first keystroke)
- **Results screen** with a speed rating, character/keystroke/error breakdown,
  and Retry / Menu / Quit options

## Requirements

- Python 3.6+
- A terminal at least 50×20 characters
- `curses`, which ships with Python on macOS/Linux. On Windows, install
  `windows-curses` (`pip install windows-curses`).

## Run

From this directory, either run the standalone script:

```bash
python typing_test.py
```

or run the package module:

```bash
python -m typing_test_pkg.main
```

## Controls

| key | action |
| --- | ------ |
| `1` / `2` / `3` / `4` | pick Easy / Medium / Hard / Quotes (menu) |
| any printable key | type the current character |
| `Backspace` | delete the last character |
| `Esc` | quit to the menu / exit |
| `R` / `M` / `Q` | Retry / Menu / Quit (results screen) |

## How WPM is measured

WPM uses the standard "5 characters = 1 word" convention: `(characters typed
/ 5) / minutes elapsed`. Accuracy is `(keystrokes − errors) / keystrokes`,
counting every keystroke including ones you later corrected.

## Project layout

```
typing_test/
├── typing_test.py        # standalone single-file version
├── typing_test_pkg/      # packaged version
│   ├── core.py           # game logic + curses UI (TypingTest, main)
│   ├── data.py           # word pools and quotes
│   ├── main.py           # entry point (curses.wrapper(main))
│   └── __init__.py
├── setup.py              # packaging metadata
└── requirements.txt      # none — standard library only
```
