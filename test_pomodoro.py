"""Tests for pomodoro.py — run with: python3 -m unittest"""

import unittest
from unittest.mock import patch

import pomodoro


class CountdownTests(unittest.TestCase):
    def test_zero_minutes_finishes_immediately(self):
        with patch("pomodoro.time.sleep") as sleep:
            pomodoro.countdown("Focus", 0)
        sleep.assert_not_called()

    def test_sleeps_once_per_second(self):
        with patch("pomodoro.time.sleep") as sleep:
            pomodoro.countdown("Focus", 0.05)  # 3 seconds
        self.assertEqual(sleep.call_count, 3)


class MainTests(unittest.TestCase):
    def test_single_round_no_break(self):
        with patch("pomodoro.countdown") as countdown:
            code = pomodoro.main(["pomodoro.py", "25", "5", "1"])
        self.assertEqual(code, 0)
        countdown.assert_called_once_with("Focus (round 1/1)", 25.0)

    def test_break_between_rounds(self):
        with patch("pomodoro.countdown") as countdown:
            pomodoro.main(["pomodoro.py", "25", "5", "2"])
        labels = [call.args[0] for call in countdown.call_args_list]
        self.assertEqual(labels, ["Focus (round 1/2)", "Break", "Focus (round 2/2)"])


if __name__ == "__main__":
    unittest.main()
