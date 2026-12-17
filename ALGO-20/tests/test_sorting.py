import unittest
import sorting as api


class Cases(unittest.TestCase):
    def test_bubble_sort_00(self):
        args = ([],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_01(self):
        args = ([0],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_02(self):
        args = ([2, 1],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [1, 2])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_03(self):
        args = ([3, 3, 3],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [3, 3, 3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_04(self):
        args = ([-2, 4, 0, -4],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [-4, -2, 0, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_05(self):
        args = ([1, 2, 3, 4],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_06(self):
        args = ([6, 5, 4, 3, 2, 1],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4, 5, 6])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_07(self):
        args = ([5, 2, 1, 2, 0, 5],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [0, 1, 2, 2, 5, 5])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_08(self):
        args = ([-3, -8, -1],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [-8, -3, -1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_bubble_sort_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20],)
        before = repr(args)
        result = api.bubble_sort(*args)
        self.assertEqual(result, [-20, -20, 0, 0, 1, 3, 100])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_00(self):
        args = ([],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_01(self):
        args = ([0],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_02(self):
        args = ([2, 1],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [1, 2])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_03(self):
        args = ([3, 3, 3],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [3, 3, 3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_04(self):
        args = ([-2, 4, 0, -4],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [-4, -2, 0, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_05(self):
        args = ([1, 2, 3, 4],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_06(self):
        args = ([6, 5, 4, 3, 2, 1],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4, 5, 6])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_07(self):
        args = ([5, 2, 1, 2, 0, 5],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [0, 1, 2, 2, 5, 5])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_08(self):
        args = ([-3, -8, -1],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [-8, -3, -1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_insertion_sort_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20],)
        before = repr(args)
        result = api.insertion_sort(*args)
        self.assertEqual(result, [-20, -20, 0, 0, 1, 3, 100])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_00(self):
        args = ([],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_01(self):
        args = ([0],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_02(self):
        args = ([2, 1],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [1, 2])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_03(self):
        args = ([3, 3, 3],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [3, 3, 3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_04(self):
        args = ([-2, 4, 0, -4],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [-4, -2, 0, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_05(self):
        args = ([1, 2, 3, 4],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_06(self):
        args = ([6, 5, 4, 3, 2, 1],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4, 5, 6])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_07(self):
        args = ([5, 2, 1, 2, 0, 5],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [0, 1, 2, 2, 5, 5])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_08(self):
        args = ([-3, -8, -1],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [-8, -3, -1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_selection_sort_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20],)
        before = repr(args)
        result = api.selection_sort(*args)
        self.assertEqual(result, [-20, -20, 0, 0, 1, 3, 100])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_00(self):
        args = ([],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_01(self):
        args = ([0],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [0])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_02(self):
        args = ([2, 1],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [1, 2])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_03(self):
        args = ([3, 3, 3],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [3, 3, 3])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_04(self):
        args = ([-2, 4, 0, -4],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [-4, -2, 0, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_05(self):
        args = ([1, 2, 3, 4],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_06(self):
        args = ([6, 5, 4, 3, 2, 1],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [1, 2, 3, 4, 5, 6])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_07(self):
        args = ([5, 2, 1, 2, 0, 5],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [0, 1, 2, 2, 5, 5])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_08(self):
        args = ([-3, -8, -1],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [-8, -3, -1])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_merge_sort_09(self):
        args = ([100, -20, 0, 3, 0, 1, -20],)
        before = repr(args)
        result = api.merge_sort(*args)
        self.assertEqual(result, [-20, -20, 0, 0, 1, 3, 100])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)
