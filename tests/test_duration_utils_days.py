import unittest
from duration_utils import parse_duration


class ParseDurationDaysTests(unittest.TestCase):
    def test_single_day(self) -> None:
        self.assertEqual(parse_duration("1d"), 86400)

    def test_days_plus_hours(self) -> None:
        self.assertEqual(parse_duration("2d4h"), 187200)

    def test_mixed_units_with_case_and_spaces(self) -> None:
        # 1d=86400 + 2h=7200 + 30m=1800 = 95400
        self.assertEqual(parse_duration("1D 2h 30M"), 95400)

    def test_days_weeks_combined(self) -> None:
        self.assertEqual(parse_duration("1w1d"), 691200)

    def test_zero_and_unknown_units(self) -> None:
        self.assertEqual(parse_duration("0d"), 0)
        self.assertEqual(parse_duration("5x"), 0)


if __name__ == "__main__":
    unittest.main()
