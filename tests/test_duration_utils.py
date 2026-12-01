import unittest

from duration_utils import parse_duration


class ParseDurationTests(unittest.TestCase):
    def test_weeks(self) -> None:
        self.assertEqual(parse_duration("1w"), 604800)

    def test_combined(self) -> None:
        self.assertEqual(parse_duration("1h30m"), 5400)

    # --- regression: the 'd' unit used to be missing from the unit table and
    # was silently skipped, so '1d' returned 0 and '2d4h' returned 14400.
    def test_days(self) -> None:
        self.assertEqual(parse_duration("1d"), 86400)

    def test_days_and_hours(self) -> None:
        self.assertEqual(parse_duration("2d4h"), 187200)

    def test_all_units(self) -> None:
        self.assertEqual(parse_duration("1w2d3h4m5s"), 604800 + 2 * 86400 + 3 * 3600 + 4 * 60 + 5)
        self.assertEqual(parse_duration("1w2d3h4m5s"), 788645)

    def test_week_plus_day(self) -> None:
        self.assertEqual(parse_duration("1w1d"), 691200)

    def test_zero_amounts(self) -> None:
        self.assertEqual(parse_duration("0d"), 0)
        self.assertEqual(parse_duration("0s"), 0)

    def test_whitespace_tolerated(self) -> None:
        self.assertEqual(parse_duration(" 1d "), 86400)
        self.assertEqual(parse_duration("2d 4h"), 187200)

    def test_empty(self) -> None:
        self.assertEqual(parse_duration(""), 0)
        self.assertEqual(parse_duration("   "), 0)

    # --- invalid input keeps the old behaviour: unmatched input contributes 0
    # and components are summed in the order given. The issue only asks for
    # the missing 'd' unit, so this PR adds no new validation.
    def test_unknown_input_returns_zero(self) -> None:
        for spec in ("1y", "5x", "1D", "abc", "d", "1"):
            with self.subTest(spec=spec):
                self.assertEqual(parse_duration(spec), 0)

    def test_partial_matches_still_summed(self) -> None:
        # Pre-existing loose parsing: the digits that match are still counted.
        self.assertEqual(parse_duration("-1d"), 86400)
        self.assertEqual(parse_duration("1d1"), 86400)

    def test_repeated_unit_summed(self) -> None:
        self.assertEqual(parse_duration("1h2h"), 10800)

    def test_out_of_order_summed(self) -> None:
        self.assertEqual(parse_duration("30m1h"), 5400)
        self.assertEqual(parse_duration("1s1d"), 86401)
        self.assertEqual(parse_duration("1m1w"), 604860)

    def test_non_string_raises_type_error(self) -> None:
        # Same as before this PR: re.findall raises TypeError on a non-string.
        with self.assertRaises(TypeError):
            parse_duration(None)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
