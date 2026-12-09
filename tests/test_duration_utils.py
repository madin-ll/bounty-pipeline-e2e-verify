import unittest
from duration_utils import parse_duration

class ParseDurationTests(unittest.TestCase):
    def test_weeks(self) -> None:
        self.assertEqual(parse_duration("1w"), 604800)

    def test_combined(self) -> None:
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_days(self) -> None:
        self.assertEqual(parse_duration("1d"), 86400)

    def test_days_with_hours(self) -> None:
        self.assertEqual(parse_duration("2d4h"), 187200)

    def test_days_are_not_dropped_between_other_units(self) -> None:
        self.assertEqual(parse_duration("1w2d"), 777600)
        self.assertEqual(parse_duration("1d2h30m15s"), 95415)

    def test_days_alone_beats_the_old_zero(self) -> None:
        self.assertGreater(parse_duration("1d"), 0)

    def test_units_are_case_insensitive(self) -> None:
        self.assertEqual(parse_duration("1D2H"), parse_duration("1d2h"))

    def test_spaces_between_amount_and_unit_are_allowed(self) -> None:
        self.assertEqual(parse_duration("2 d 4 h"), 187200)

    def test_order_of_parts_does_not_matter(self) -> None:
        self.assertEqual(parse_duration("4h2d"), parse_duration("2d4h"))
