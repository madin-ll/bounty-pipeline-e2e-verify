import unittest
from duration_utils import parse_duration


class ParseDurationTests(unittest.TestCase):
    def test_weeks(self) -> None:
        self.assertEqual(parse_duration("1w"), 604800)

    def test_days(self) -> None:
        self.assertEqual(parse_duration("1d"), 86400)

    def test_days_with_hours(self) -> None:
        self.assertEqual(parse_duration("2d4h"), 187200)

    def test_mixed_units_including_days(self) -> None:
        self.assertEqual(parse_duration("1w2d3h4m5s"), 788645)
        self.assertEqual(parse_duration("1d12h30m"), 129000)

    def test_combined(self) -> None:
        self.assertEqual(parse_duration("1h30m"), 5400)
