import unittest
import text_ops as api


class Cases(unittest.TestCase):
    def test_reverse_text_00(self):
        args = ('',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, '')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_01(self):
        args = ('a',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'a')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_02(self):
        args = ('aa',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'aa')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_03(self):
        args = ('abca',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'acba')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_04(self):
        args = ('aabccaaa',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'aaaccbaa')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_05(self):
        args = ('racecar',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'racecar')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_06(self):
        args = ('Ab A',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'A bA')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_07(self):
        args = ('banana',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'ananab')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_08(self):
        args = ('12 12',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, '21 21')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_reverse_text_09(self):
        args = ('é😊é',)
        before = repr(args)
        result = api.reverse_text(*args)
        self.assertEqual(result, 'é😊é')
        self.assertIs(type(result), str)
        self.assertEqual(repr(args), before)

    def test_palindrome_00(self):
        args = ('',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_01(self):
        args = ('a',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_02(self):
        args = ('aa',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_03(self):
        args = ('abca',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_04(self):
        args = ('aabccaaa',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_05(self):
        args = ('racecar',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_06(self):
        args = ('Ab A',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_07(self):
        args = ('banana',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_08(self):
        args = ('12 12',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_palindrome_09(self):
        args = ('é😊é',)
        before = repr(args)
        result = api.palindrome(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_first_unique_00(self):
        args = ('',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, -1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_01(self):
        args = ('a',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_02(self):
        args = ('aa',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, -1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_03(self):
        args = ('abca',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_04(self):
        args = ('aabccaaa',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_05(self):
        args = ('racecar',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_06(self):
        args = ('Ab A',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_07(self):
        args = ('banana',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_08(self):
        args = ('12 12',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_first_unique_09(self):
        args = ('é😊é',)
        before = repr(args)
        result = api.first_unique(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_encode_runs_00(self):
        args = ('',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_01(self):
        args = ('a',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('a', 1)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_02(self):
        args = ('aa',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('a', 2)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_03(self):
        args = ('abca',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('a', 1), ('b', 1), ('c', 1), ('a', 1)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_04(self):
        args = ('aabccaaa',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('a', 2), ('b', 1), ('c', 2), ('a', 3)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_05(self):
        args = ('racecar',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('r', 1), ('a', 1), ('c', 1), ('e', 1), ('c', 1), ('a', 1), ('r', 1)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_06(self):
        args = ('Ab A',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('A', 1), ('b', 1), (' ', 1), ('A', 1)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_07(self):
        args = ('banana',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('b', 1), ('a', 1), ('n', 1), ('a', 1), ('n', 1), ('a', 1)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_08(self):
        args = ('12 12',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('1', 1), ('2', 1), (' ', 1), ('1', 1), ('2', 1)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)

    def test_encode_runs_09(self):
        args = ('é😊é',)
        before = repr(args)
        result = api.encode_runs(*args)
        self.assertEqual(result, [('é', 1), ('😊', 1), ('é', 1)])
        self.assertIs(type(result), list)
        self.assertEqual(repr(args), before)
