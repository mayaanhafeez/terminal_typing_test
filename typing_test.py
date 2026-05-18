#!/usr/bin/env python3
"""
Terminal Real-Time Typing Test
A curses-based typing test with live WPM, accuracy, and color feedback.
"""

import curses
import time
import random
import textwrap

# Word pools by difficulty
EASY_WORDS = [
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "it",
    "for", "not", "on", "with", "he", "as", "you", "do", "at", "this",
    "but", "his", "by", "from", "they", "we", "say", "her", "she", "or",
    "an", "will", "my", "one", "all", "would", "there", "their", "what",
    "so", "up", "out", "if", "about", "who", "get", "which", "go", "me",
    "when", "make", "can", "like", "time", "no", "just", "him", "know",
    "take", "people", "into", "year", "your", "good", "some", "could",
    "them", "see", "other", "than", "then", "now", "look", "only", "come",
    "its", "over", "think", "also", "back", "after", "use", "two", "how",
    "our", "work", "first", "well", "way", "even", "new", "want", "day",
    "any", "give", "most", "find", "here", "thing", "many", "long"
]

MEDIUM_WORDS = [
    "about", "above", "accept", "across", "already", "always", "among",
    "answer", "become", "before", "begin", "behind", "believe", "between",
    "beyond", "brought", "building", "business", "capital", "central",
    "certain", "change", "children", "company", "complete", "computer",
    "consider", "control", "country", "current", "decided", "develop",
    "different", "during", "economic", "education", "enough", "example",
    "experience", "family", "federal", "finally", "following", "foreign",
    "forward", "general", "government", "growing", "happened", "himself",
    "history", "however", "hundred", "important", "include", "increase",
    "industry", "information", "interest", "international", "language",
    "learning", "material", "members", "military", "million", "minutes",
    "morning", "movement", "national", "natural", "nothing", "number",
    "personal", "picture", "playing", "political", "possible", "power",
    "president", "private", "probably", "problem", "process", "program",
    "provide", "public", "quality", "question", "reading", "reason",
    "received", "record", "report", "research", "result", "running"
]

HARD_WORDS = [
    "acknowledge", "acquisition", "approximately", "architecture",
    "bureaucratic", "catastrophe", "circumstances", "collaboration",
    "comprehensive", "consequently", "controversial", "cryptocurrency",
    "determination", "distinguished", "electromagnetic", "entrepreneurial",
    "environmental", "extraordinary", "fundamentally", "implementation",
    "infrastructure", "investigation", "jurisdiction", "knowledgeable",
    "manufacturing", "miscellaneous", "nevertheless", "opportunities",
    "organizational", "pharmaceutical", "philosophical", "predominantly",
    "psychological", "questionnaire", "recommendation", "rehabilitation",
    "representative", "responsibility", "simultaneously", "sophisticated",
    "straightforward", "superintendent", "technological", "transformation",
    "understanding", "vulnerability", "archaeological", "consciousness",
    "disproportionate", "hypothetical", "inconvenience", "mathematical",
    "overwhelmingly", "parliamentary", "revolutionary", "unprecedented"
]

QUOTES = [
    "The only way to do great work is to love what you do.",
    "In the middle of difficulty lies opportunity.",
    "Life is what happens when you are busy making other plans.",
    "The future belongs to those who believe in the beauty of their dreams.",
    "It does not matter how slowly you go as long as you do not stop.",
    "The best time to plant a tree was twenty years ago. The second best time is now.",
    "Your time is limited so do not waste it living someone else's life.",
    "Strive not to be a success but rather to be of value.",
    "The mind is everything. What you think you become.",
    "An unexamined life is not worth living.",
    "Everything you have ever wanted is on the other side of fear.",
    "Success is not final and failure is not fatal. It is the courage to continue that counts.",
    "Believe you can and you are halfway there.",
    "The only impossible journey is the one you never begin.",
    "What we achieve inwardly will change outer reality.",
]


def generate_text(mode, word_count=30):
    """Generate target text based on difficulty mode."""
    if mode == "easy":
        words = random.choices(EASY_WORDS, k=word_count)
    elif mode == "medium":
        words = random.choices(MEDIUM_WORDS, k=word_count)
    elif mode == "hard":
        words = random.choices(HARD_WORDS, k=word_count)
    elif mode == "quotes":
        return random.choice(QUOTES)
    return " ".join(words)


def wrap_text(text, width):
    """Wrap text to fit within given width, return list of lines."""
    return textwrap.wrap(text, width=width)


class TypingTest:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.setup_colors()
        self.state = "menu"  # menu, countdown, typing, results

    def setup_colors(self):
        curses.start_color()
        curses.use_default_colors()
        curses.init_pair(1, curses.COLOR_GREEN, -1)    # correct
        curses.init_pair(2, curses.COLOR_RED, -1)       # incorrect
        curses.init_pair(3, curses.COLOR_YELLOW, -1)    # current cursor
        curses.init_pair(4, curses.COLOR_CYAN, -1)      # UI accents
        curses.init_pair(5, curses.COLOR_WHITE, -1)     # untyped
        curses.init_pair(6, curses.COLOR_BLACK, curses.COLOR_YELLOW)  # highlight
        curses.init_pair(7, curses.COLOR_MAGENTA, -1)   # title
        curses.init_pair(8, curses.COLOR_WHITE, curses.COLOR_RED)     # error highlight

        self.COLOR_CORRECT = curses.color_pair(1) | curses.A_BOLD
        self.COLOR_INCORRECT = curses.color_pair(2) | curses.A_BOLD
        self.COLOR_CURSOR = curses.color_pair(6) | curses.A_BOLD
        self.COLOR_ACCENT = curses.color_pair(4) | curses.A_BOLD
        self.COLOR_UNTYPED = curses.color_pair(5) | curses.A_DIM
        self.COLOR_TITLE = curses.color_pair(7) | curses.A_BOLD
        self.COLOR_ERROR_BG = curses.color_pair(8)

    def draw_box(self, y, x, h, w, title=""):
        """Draw a box with optional title."""
        try:
            # corners
            self.stdscr.addch(y, x, curses.ACS_ULCORNER, self.COLOR_ACCENT)
            self.stdscr.addch(y, x + w - 1, curses.ACS_URCORNER, self.COLOR_ACCENT)
            self.stdscr.addch(y + h - 1, x, curses.ACS_LLCORNER, self.COLOR_ACCENT)
            self.stdscr.addch(y + h - 1, x + w - 1, curses.ACS_LRCORNER, self.COLOR_ACCENT)
            # horizontal
            for i in range(1, w - 1):
                self.stdscr.addch(y, x + i, curses.ACS_HLINE, self.COLOR_ACCENT)
                self.stdscr.addch(y + h - 1, x + i, curses.ACS_HLINE, self.COLOR_ACCENT)
            # vertical
            for i in range(1, h - 1):
                self.stdscr.addch(y + i, x, curses.ACS_VLINE, self.COLOR_ACCENT)
                self.stdscr.addch(y + i, x + w - 1, curses.ACS_VLINE, self.COLOR_ACCENT)
            # title
            if title:
                title_str = f" {title} "
                tx = x + (w - len(title_str)) // 2
                self.stdscr.addstr(y, tx, title_str, self.COLOR_TITLE)
        except curses.error:
            pass

    def center_text(self, y, text, attr=0):
        """Print centered text."""
        h, w = self.stdscr.getmaxyx()
        x = max(0, (w - len(text)) // 2)
        try:
            self.stdscr.addstr(y, x, text[:w-1], attr)
        except curses.error:
            pass

    def show_menu(self):
        """Show the main menu."""
        self.stdscr.clear()
        h, w = self.stdscr.getmaxyx()

        if h < 20 or w < 50:
            self.center_text(h // 2, "Terminal too small! Resize to at least 50x20.")
            self.stdscr.refresh()
            return None

        # Title
        title_art = [
            "╔╦╗┬ ┬┌─┐┬┌┐┌┌─┐  ╔╦╗┌─┐┌─┐┌┬┐",
            " ║ └┬┘├─┘│││││ ┬   ║ ├┤ └─┐ │ ",
            " ╩  ┴ ┴  ┴┘└┘└─┘   ╩ └─┘└─┘ ┴ ",
        ]
        start_y = 2
        for i, line in enumerate(title_art):
            self.center_text(start_y + i, line, self.COLOR_TITLE)

        # Menu box
        box_w = 40
        box_h = 14
        box_x = (w - box_w) // 2
        box_y = start_y + 5
        self.draw_box(box_y, box_x, box_h, box_w, "Select Mode")

        modes = [
            ("1", "Easy", "common short words"),
            ("2", "Medium", "longer vocabulary"),
            ("3", "Hard", "complex words"),
            ("4", "Quotes", "famous quotes"),
        ]

        for i, (key, name, desc) in enumerate(modes):
            y = box_y + 2 + i * 2
            self.stdscr.addstr(y, box_x + 4, f"[", self.COLOR_UNTYPED)
            self.stdscr.addstr(y, box_x + 5, key, self.COLOR_ACCENT)
            self.stdscr.addstr(y, box_x + 6, f"]  ", self.COLOR_UNTYPED)
            self.stdscr.addstr(y, box_x + 9, f"{name:<8}", curses.A_BOLD)
            self.stdscr.addstr(y, box_x + 18, f"- {desc}", self.COLOR_UNTYPED)

        quit_y = box_y + box_h - 2
        self.stdscr.addstr(quit_y, box_x + 4, "[", self.COLOR_UNTYPED)
        self.stdscr.addstr(quit_y, box_x + 5, "q", self.COLOR_ACCENT)
        self.stdscr.addstr(quit_y, box_x + 6, "]  ", self.COLOR_UNTYPED)
        self.stdscr.addstr(quit_y, box_x + 9, "Quit", curses.A_BOLD)

        self.center_text(h - 2, "Press a key to select mode", self.COLOR_UNTYPED)

        self.stdscr.refresh()

        while True:
            key = self.stdscr.getch()
            if key == ord('1'):
                return "easy"
            elif key == ord('2'):
                return "medium"
            elif key == ord('3'):
                return "hard"
            elif key == ord('4'):
                return "quotes"
            elif key == ord('q') or key == 27:
                return "quit"

    def countdown(self):
        """Show a 3-2-1-GO countdown."""
        h, w = self.stdscr.getmaxyx()
        for n in ["3", "2", "1", "GO!"]:
            self.stdscr.clear()
            self.center_text(h // 2, n, self.COLOR_TITLE)
            self.stdscr.refresh()
            time.sleep(0.6)

    def run_test(self, mode):
        """Run the actual typing test."""
        h, w = self.stdscr.getmaxyx()
        text_width = min(w - 6, 70)
        target = generate_text(mode, word_count=25 if mode != "quotes" else 0)
        lines = wrap_text(target, text_width)
        total_chars = len(target)

        typed = []           # list of characters typed by user
        start_time = None
        errors = 0
        total_keystrokes = 0

        # Map from flat index to (line, col) position
        flat_to_pos = []
        idx = 0
        for line_i, line in enumerate(lines):
            for col_i in range(len(line)):
                flat_to_pos.append((line_i, col_i))
                idx += 1

        text_start_y = max(3, (h - len(lines)) // 2 - 3)
        text_start_x = max(2, (w - text_width) // 2)

        self.stdscr.nodelay(True)
        self.stdscr.timeout(50)

        while True:
            self.stdscr.erase()

            # Header bar
            elapsed = 0
            wpm = 0
            accuracy = 100.0
            progress = len(typed) / total_chars * 100 if total_chars > 0 else 0

            if start_time and len(typed) > 0:
                elapsed = time.time() - start_time
                minutes = elapsed / 60
                if minutes > 0:
                    word_count = len(typed) / 5
                    wpm = word_count / minutes
                if total_keystrokes > 0:
                    accuracy = max(0, (total_keystrokes - errors) / total_keystrokes * 100)

            # Stats line
            stats_y = text_start_y - 2
            self.draw_box(stats_y - 1, text_start_x - 1, 3, text_width + 2)

            stats = f" WPM: {wpm:5.1f}  │  Accuracy: {accuracy:5.1f}%  │  Time: {elapsed:5.1f}s  │  Progress: {progress:4.1f}% "
            try:
                sx = text_start_x + (text_width - len(stats)) // 2
                self.stdscr.addstr(stats_y, max(0, sx), stats[:w-1], self.COLOR_ACCENT)
            except curses.error:
                pass

            # Render text with coloring
            char_offset = 0
            for line_i, line in enumerate(lines):
                y = text_start_y + 1 + line_i * 2
                if y >= h - 2:
                    break
                for col_i, ch in enumerate(line):
                    flat_idx = char_offset + col_i
                    x = text_start_x + col_i

                    if flat_idx < len(typed):
                        if typed[flat_idx] == ch:
                            attr = self.COLOR_CORRECT
                        else:
                            attr = self.COLOR_ERROR_BG
                    elif flat_idx == len(typed):
                        attr = self.COLOR_CURSOR
                    else:
                        attr = self.COLOR_UNTYPED

                    try:
                        self.stdscr.addstr(y, x, ch, attr)
                    except curses.error:
                        pass
                # Account for the space consumed by the line break (except last line)
                char_offset += len(line) + (1 if line_i < len(lines) - 1 else 0)

            # Bottom instructions
            try:
                self.center_text(h - 1, "ESC = quit  │  Backspace = delete", self.COLOR_UNTYPED)
            except curses.error:
                pass

            self.stdscr.refresh()

            # Check completion
            if len(typed) >= total_chars:
                break

            # Input handling
            try:
                key = self.stdscr.getch()
            except curses.error:
                continue

            if key == -1:
                continue
            elif key == 27:  # ESC
                return None
            elif key in (curses.KEY_BACKSPACE, 127, 8):
                if typed:
                    typed.pop()
            elif 32 <= key <= 126:  # printable characters
                if start_time is None:
                    start_time = time.time()
                ch = chr(key)
                total_keystrokes += 1
                flat_idx = len(typed)
                if flat_idx < total_chars and ch != target[flat_idx]:
                    errors += 1
                typed.append(ch)

        # Final stats
        end_time = time.time()
        total_time = end_time - start_time if start_time else 1
        final_minutes = total_time / 60
        final_wpm = (len(typed) / 5) / final_minutes if final_minutes > 0 else 0
        final_accuracy = max(0, (total_keystrokes - errors) / total_keystrokes * 100) if total_keystrokes > 0 else 100

        # Count correct characters
        correct_chars = sum(1 for i, ch in enumerate(typed) if i < len(target) and ch == target[i])

        return {
            "wpm": final_wpm,
            "accuracy": final_accuracy,
            "time": total_time,
            "total_chars": total_chars,
            "correct_chars": correct_chars,
            "errors": errors,
            "keystrokes": total_keystrokes,
        }

    def show_results(self, results):
        """Show the results screen."""
        self.stdscr.nodelay(False)
        self.stdscr.timeout(-1)
        self.stdscr.clear()
        h, w = self.stdscr.getmaxyx()

        box_w = 44
        box_h = 16
        box_x = (w - box_w) // 2
        box_y = max(1, (h - box_h) // 2 - 1)

        self.draw_box(box_y, box_x, box_h, box_w, "Results")

        wpm = results["wpm"]

        # Rating
        if wpm >= 80:
            rating = "⚡ BLAZING FAST!"
            rating_attr = self.COLOR_TITLE
        elif wpm >= 60:
            rating = "🔥 Excellent!"
            rating_attr = self.COLOR_CORRECT
        elif wpm >= 40:
            rating = "👍 Good job!"
            rating_attr = self.COLOR_ACCENT
        elif wpm >= 25:
            rating = "📝 Keep practicing!"
            rating_attr = self.COLOR_UNTYPED
        else:
            rating = "🐢 Slow and steady!"
            rating_attr = self.COLOR_UNTYPED

        cy = box_y + 2
        self.center_text(cy, rating, rating_attr)

        cy += 2
        data = [
            ("Speed",      f"{results['wpm']:.1f} WPM"),
            ("Accuracy",   f"{results['accuracy']:.1f}%"),
            ("Time",       f"{results['time']:.1f} seconds"),
            ("Characters", f"{results['correct_chars']}/{results['total_chars']}"),
            ("Keystrokes", f"{results['keystrokes']}"),
            ("Errors",     f"{results['errors']}"),
        ]

        for label, value in data:
            try:
                self.stdscr.addstr(cy, box_x + 4, f"{label + ':':<14}", curses.A_BOLD)
                self.stdscr.addstr(cy, box_x + 18, value, self.COLOR_ACCENT)
            except curses.error:
                pass
            cy += 1

        cy += 1
        self.center_text(cy, "[R] Retry  [M] Menu  [Q] Quit", self.COLOR_UNTYPED)

        self.stdscr.refresh()

        while True:
            key = self.stdscr.getch()
            if key == ord('r'):
                return "retry"
            elif key == ord('m'):
                return "menu"
            elif key == ord('q') or key == 27:
                return "quit"

    def run(self):
        """Main loop."""
        curses.curs_set(0)
        self.stdscr.keypad(True)

        last_mode = None

        while True:
            if self.state == "menu":
                mode = self.show_menu()
                if mode == "quit":
                    break
                if mode:
                    last_mode = mode
                    self.state = "countdown"

            elif self.state == "countdown":
                self.countdown()
                self.state = "typing"

            elif self.state == "typing":
                results = self.run_test(last_mode)
                if results is None:
                    self.state = "menu"
                else:
                    self.state = "results"
                    self.results = results

            elif self.state == "results":
                action = self.show_results(self.results)
                if action == "retry":
                    self.state = "countdown"
                elif action == "menu":
                    self.state = "menu"
                else:
                    break


def main(stdscr):
    app = TypingTest(stdscr)
    app.run()


if __name__ == "__main__":
    curses.wrapper(main)
