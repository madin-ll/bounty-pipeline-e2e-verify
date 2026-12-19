import unittest
from duration_utils import parse_duration


class TestDayDurations(unittest.TestCase):
    def test_duration_units(self):
        for spec, expected in [
            ("1d", 86400), ("2d4h", 187200), ("0d", 0),
            ("1w2d3h4m5s", 788645), ("1h30m", 5400),
            ("1d2d", 259200), ("", 0), ("365d", 31536000),
        ]:
            with self.subTest(spec=spec):
                self.assertEqual(parse_duration(spec), expected)


if __name__ == "__main__":
    unittest.main()
