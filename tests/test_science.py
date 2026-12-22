"""Reference-table checks require only the Python standard library."""
import math
import unittest
from io import StringIO
from unittest.mock import Mock

from src.science import compare, forces, trig


def verify(text, targets, tolerances):
    path = Mock()
    path.name = "trial.csv"
    path.open.return_value = StringIO(text)
    return compare(path, targets, tolerances)


class ScienceTests(unittest.TestCase):
    def test_float_angles_keep_exact_symmetries(self):
        for angle in (-90, 0, 90, 180, 270, 360):
            self.assertEqual(trig(float(angle)), trig(angle))
        self.assertEqual(trig(90.0), (1, 0))

    def test_missing_tolerance_does_not_skip_the_last_column(self):
        with self.assertRaisesRegex(ValueError, "tolerance"):
            verify("1,99", [(1, 2)], (0,))

    def test_empty_table_is_not_a_successful_comparison(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            verify("", [], (0,))

    def test_non_numeric_cell_identifies_row_and_column(self):
        with self.assertRaisesRegex(ValueError, "record 2, column 2"):
            verify("1,2\n3,unknown", [(1, 2), (3, 4)], (0, 0))

    def test_zero_denominators_are_explicit(self):
        self.assertEqual(verify("Inf,NaN", [(math.inf, math.nan)], (0, 0)), 1)
        with self.assertRaises(ValueError):
            verify("NaN", [(1,)], (0,))

    def test_transverse_force_and_charge_sign(self):
        cases = [row for row in forces() if row[1:6] == (1, 90, 0, 100, 1e6)]
        self.assertEqual(len(cases), 2)
        for row in cases:
            self.assertEqual((row[6], row[8]), (0, 0))
            self.assertAlmostEqual(row[7] / 1e-17, row[0] * 1.602176634)
            self.assertAlmostEqual(row[-1], 1e-4)


if __name__ == "__main__":
    unittest.main()
