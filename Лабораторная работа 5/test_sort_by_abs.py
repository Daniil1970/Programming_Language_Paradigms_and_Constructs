import unittest

from sort_by_abs import sort_by_abs


class SortByAbsTests(unittest.TestCase):
    def test_mixed_numbers_in_descending_absolute_order(self):
        self.assertEqual(sort_by_abs([4, -30, 0, -4, 123]), [123, -30, 4, -4, 0])

    def test_equal_absolute_values_keep_input_order(self):
        self.assertEqual(sort_by_abs([-5, 5, 5, -5]), [-5, 5, 5, -5])

    def test_empty_input_returns_empty_list(self):
        self.assertEqual(sort_by_abs([]), [])

    def test_input_list_is_unchanged(self):
        numbers = [1, -3, 2]
        sort_by_abs(numbers)
        self.assertEqual(numbers, [1, -3, 2])
