import unittest
from duration_utils import parse_duration

class ParseDurationTests(unittest.TestCase):
    def test_weeks(self) -> None:
        self.assertEqual(parse_duration("1w"), 604800)

    def test_combined(self) -> None:
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_days(self) -> None:
        self.assertEqual(parse_duration("2d"), 172800)

    def test_days_combined(self) -> None:
        self.assertEqual(parse_duration("1w2d3h4m5s"), 604800 + 172800 + 10800 + 240 + 5)
