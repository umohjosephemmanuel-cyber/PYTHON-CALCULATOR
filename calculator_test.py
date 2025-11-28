import unittest
import calculator


class Calculator(unittest.TestCase):

    def test_addition(self):
       actual = calculator.addition(3,4)
       expected = 7
       self.assertEqual(actual, expected)

    def test_subtraction(self):
        actual = calculator.subtraction(8,4)
        expected = 4
        self.assertEqual(actual, expected)


    def test_multiplication(self):
        actual = calculator.multiplication(10,5)
        expected = 50
        self.assertEqual(actual, expected)


    def test_division(self):
        actual = calculator.division(100, 10)
        expected = 10
        self.assertEqual(actual, expected)

    def test_square_root(self):
        actual = calculator.square_root(10)
        expected = 10
        self.assertEqual(actual, expected)

