import unittest
from duration_utils import parse_duration

class ParseDurationTests(unittest.TestCase):
    def test_weeks(self) -> None:
        self.assertEqual(parse_duration("1w"), 604800)

    def test_days(self) -> None:
        self.assertEqual(parse_duration("1d"), 86400)

    def test_days_combined_hours(self) -> None:
        self.assertEqual(parse_duration("2d4h"), 187200)

    def test_weeks_days_combined(self) -> None:
        self.assertEqual(parse_duration("1w2d"), 777600)

    def test_all_units(self) -> None:
        self.assertEqual(parse_duration("1w2d3h4m5s"), 788645)

    def test_combined(self) -> None:
        self.assertEqual(parse_duration("1h30m"), 5400)
