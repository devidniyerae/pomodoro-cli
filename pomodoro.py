#!/usr/bin/env python3
"""A tiny Pomodoro timer for the terminal.

Usage:
    python3 pomodoro.py [work_minutes] [break_minutes] [rounds]

Defaults to the classic 25/5 split for 4 rounds. Press Ctrl+C to stop.
"""

import sys
import time


def countdown(label, minutes):
    total = int(minutes * 60)
    print(f"\n{label} - {minutes:g} min")
    for remaining in range(total, -1, -1):
        mins, secs = divmod(remaining, 60)
        print(f"\r  {mins:02d}:{secs:02d} remaining ", end="", flush=True)
        if remaining:
            time.sleep(1)
    print(f"\r  {label} done.              ")


def main(argv):
    work = float(argv[1]) if len(argv) > 1 else 25
    rest = float(argv[2]) if len(argv) > 2 else 5
    rounds = int(argv[3]) if len(argv) > 3 else 4
    try:
        for round_no in range(1, rounds + 1):
            countdown(f"Focus (round {round_no}/{rounds})", work)
            if round_no < rounds:
                countdown("Break", rest)
    except KeyboardInterrupt:
        print("\nStopped early. See you next session.")
        return 130
    print("\nAll rounds complete. Nice work!")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
