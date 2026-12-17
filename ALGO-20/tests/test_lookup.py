import unittest
import lookup as api


class Cases(unittest.TestCase):
    def test_linear_first_00(self):
        args = ([], 1)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, -1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_01(self):
        args = ([0], 0)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_02(self):
        args = ([1, 2], 0)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, -1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_03(self):
        args = ([3, 3, 3], 3)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_04(self):
        args = ([-4, -2, 0, 4], 4)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_05(self):
        args = ([1, 2, 3, 4], 6)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, -1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_06(self):
        args = ([1, 2, 3, 4, 5, 6], 3)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_07(self):
        args = ([0, 1, 2, 2, 5, 5], 2)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_08(self):
        args = ([-8, -3, -1], -5)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, -1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_linear_first_09(self):
        args = ([-20, -20, 0, 0, 1, 3, 100], 0)
        before = repr(args)
        result = api.linear_first(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_00(self):
        args = ([], 1)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_01(self):
        args = ([0], 0)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_02(self):
        args = ([1, 2], 0)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_03(self):
        args = ([3, 3, 3], 3)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_04(self):
        args = ([-4, -2, 0, 4], 4)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_05(self):
        args = ([1, 2, 3, 4], 6)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 4)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_06(self):
        args = ([1, 2, 3, 4, 5, 6], 3)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_07(self):
        args = ([0, 1, 2, 2, 5, 5], 2)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_08(self):
        args = ([-8, -3, -1], -5)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lower_bound_09(self):
        args = ([-20, -20, 0, 0, 1, 3, 100], 0)
        before = repr(args)
        result = api.lower_bound(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_00(self):
        args = ([], 1)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_01(self):
        args = ([0], 0)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_02(self):
        args = ([1, 2], 0)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_03(self):
        args = ([3, 3, 3], 3)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_04(self):
        args = ([-4, -2, 0, 4], 4)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 4)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_05(self):
        args = ([1, 2, 3, 4], 6)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 4)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_06(self):
        args = ([1, 2, 3, 4, 5, 6], 3)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_07(self):
        args = ([0, 1, 2, 2, 5, 5], 2)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 4)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_08(self):
        args = ([-8, -3, -1], -5)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_upper_bound_09(self):
        args = ([-20, -20, 0, 0, 1, 3, 100], 0)
        before = repr(args)
        result = api.upper_bound(*args)
        self.assertEqual(result, 4)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_00(self):
        args = ([], 1)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_01(self):
        args = ([0], 0)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_02(self):
        args = ([1, 2], 0)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_03(self):
        args = ([3, 3, 3], 3)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_04(self):
        args = ([-4, -2, 0, 4], 4)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_05(self):
        args = ([1, 2, 3, 4], 6)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_06(self):
        args = ([1, 2, 3, 4, 5, 6], 3)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_07(self):
        args = ([0, 1, 2, 2, 5, 5], 2)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_08(self):
        args = ([-8, -3, -1], -5)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_count_key_09(self):
        args = ([-20, -20, 0, 0, 1, 3, 100], 0)
        before = repr(args)
        result = api.count_key(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)
