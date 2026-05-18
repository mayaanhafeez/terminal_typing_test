#!/usr/bin/env python3
"""Terminal Real-Time Typing Test - Entry Point"""

import curses
from typing_test_pkg.core import main

if __name__ == "__main__":
    curses.wrapper(main)