import unittest

from grades import average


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
