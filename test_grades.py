import unittest

from grades import average, required_grade


class AverageTest(unittest.TestCase):
    def test_fraction(self):
        self.assertAlmostEqual(average([6, 8, 9]), 23 / 3)

    def test_limits(self):
        self.assertEqual(average([0, 10]), 5)

    def test_one_grade(self):
        self.assertEqual(average([8]), 8)

    def test_empty(self):
        with self.assertRaises(ValueError):
            average([])

    def test_wrong_grade(self):
        for grade in (-1, 11):
            with self.assertRaises(ValueError):
                average([7, grade])


class RequiredGradeTest(unittest.TestCase):
    def test_exact_target(self):
        self.assertEqual(required_grade([7, 8], 8), 9)

    def test_ten_is_enough(self):
        self.assertEqual(required_grade([6, 8], 8), 10)

    def test_unreachable(self):
        self.assertIsNone(required_grade([4, 5], 8))

    def test_any_grade(self):
        self.assertEqual(required_grade([9, 10], 6), 0)

    def test_invalid_target(self):
        with self.assertRaises(ValueError):
            required_grade([7, 8], 11)

    def test_negative_target(self):
        with self.assertRaises(ValueError):
            required_grade([7, 8], -1)

    def test_invalid_grade(self):
        with self.assertRaises(ValueError):
            required_grade([8, 11], 8)
