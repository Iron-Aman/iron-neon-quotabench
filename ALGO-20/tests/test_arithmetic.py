import unittest
import arithmetic as api


class Cases(unittest.TestCase):
    def test_gcd_00(self):
        args = (0, 0)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_01(self):
        args = (0, 7)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 7)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_02(self):
        args = (8, 0)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 8)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_03(self):
        args = (1, 1)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_04(self):
        args = (4, 6)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_05(self):
        args = (21, 14)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 7)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_06(self):
        args = (13, 17)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_07(self):
        args = (48, 18)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 6)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_08(self):
        args = (100, 25)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 25)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_gcd_09(self):
        args = (270, 192)
        before = repr(args)
        result = api.gcd(*args)
        self.assertEqual(result, 6)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_00(self):
        args = (0, 0)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_01(self):
        args = (0, 7)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_02(self):
        args = (8, 0)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_03(self):
        args = (1, 1)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_04(self):
        args = (4, 6)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 12)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_05(self):
        args = (21, 14)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 42)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_06(self):
        args = (13, 17)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 221)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_07(self):
        args = (48, 18)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 144)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_08(self):
        args = (100, 25)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 100)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_lcm_09(self):
        args = (270, 192)
        before = repr(args)
        result = api.lcm(*args)
        self.assertEqual(result, 8640)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_00(self):
        args = (0,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_01(self):
        args = (1,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_02(self):
        args = (2,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 1)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_03(self):
        args = (3,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 2)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_04(self):
        args = (4,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 3)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_05(self):
        args = (7,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 13)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_06(self):
        args = (10,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 55)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_07(self):
        args = (13,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 233)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_08(self):
        args = (25,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 75025)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_fibonacci_09(self):
        args = (31,)
        before = repr(args)
        result = api.fibonacci(*args)
        self.assertEqual(result, 1346269)
        self.assertIs(type(result), int)
        self.assertEqual(repr(args), before)

    def test_is_prime_00(self):
        args = (0,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_01(self):
        args = (1,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_02(self):
        args = (2,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_03(self):
        args = (3,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_04(self):
        args = (4,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_05(self):
        args = (7,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_06(self):
        args = (10,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_07(self):
        args = (13,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_08(self):
        args = (25,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, False)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)

    def test_is_prime_09(self):
        args = (31,)
        before = repr(args)
        result = api.is_prime(*args)
        self.assertEqual(result, True)
        self.assertIs(type(result), bool)
        self.assertEqual(repr(args), before)
