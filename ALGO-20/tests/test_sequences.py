import unittest
import sequences as api


class Cases(unittest.TestCase):
    def test_prefix_sums_00(self):
        args = ([],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_01(self):
        args = ([0],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_02(self):
        args = ([2, 1],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [2, 3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_03(self):
        args = ([3, 3, 3],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [3, 6, 9])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_04(self):
        args = ([-2, 4, 0, -4],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [-2, 2, 2, -2])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_05(self):
        args = ([1, 2, 3, 4],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [1, 3, 6, 10])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_06(self):
        args = ([6, 5, 4, 3, 2, 1],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [6, 11, 15, 18, 20, 21])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_07(self):
        args = ([5, 2, 1, 2, 0, 5],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [5, 7, 8, 10, 10, 15])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_08(self):
        args = ([-3, -8, -1],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [-3, -11, -12])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_prefix_sums_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20],)
        before = repr(args)
        result = api.prefix_sums(*args)
        self.assertEqual(result, [100, 80, 80, 83, 83, 84, 64])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_00(self):
        args = ([],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_01(self):
        args = ([0],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_02(self):
        args = ([2, 1],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [2, 1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_03(self):
        args = ([3, 3, 3],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_04(self):
        args = ([-2, 4, 0, -4],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [-2, 4, 0, -4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_05(self):
        args = ([1, 2, 3, 4],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_06(self):
        args = ([6, 5, 4, 3, 2, 1],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [6, 5, 4, 3, 2, 1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_07(self):
        args = ([5, 2, 1, 2, 0, 5],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [5, 2, 1, 0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_08(self):
        args = ([-3, -8, -1],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [-3, -8, -1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_stable_unique_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20],)
        before = repr(args)
        result = api.stable_unique(*args)
        self.assertEqual(result, [100, -20, 0, 3, 1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_max_subarray_00(self):
        args = ([],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_01(self):
        args = ([0],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_02(self):
        args = ([2, 1],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_03(self):
        args = ([3, 3, 3],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 9)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_04(self):
        args = ([-2, 4, 0, -4],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 4)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_05(self):
        args = ([1, 2, 3, 4],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 10)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_06(self):
        args = ([6, 5, 4, 3, 2, 1],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 21)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_07(self):
        args = ([5, 2, 1, 2, 0, 5],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 15)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_08(self):
        args = ([-3, -8, -1],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, -1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_max_subarray_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20],)
        before = repr(args)
        result = api.max_subarray(*args)
        self.assertEqual(result, 100)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_rotate_right_00(self):
        args = ([], 3)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_01(self):
        args = ([0], 0)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_02(self):
        args = ([2, 1], 1)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [1, 2])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_03(self):
        args = ([3, 3, 3], 2)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [3, 3, 3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_04(self):
        args = ([-2, 4, 0, -4], -1)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [4, 0, -4, -2])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_05(self):
        args = ([1, 2, 3, 4], 8)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_06(self):
        args = ([6, 5, 4, 3, 2, 1], 0)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [6, 5, 4, 3, 2, 1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_07(self):
        args = ([5, 2, 1, 2, 0, 5], 3)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [2, 0, 5, 5, 2, 1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_08(self):
        args = ([-3, -8, -1], -7)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [-8, -1, -3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_rotate_right_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20], 1)
        before = repr(args)
        result = api.rotate_right(*args)
        self.assertEqual(result, [-20, 100, -20, 0, 3, 0, 1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)
