import unittest
import animal


class MyTestCase(unittest.TestCase):
    def test_dog(self):
        actual = animal.dog()
        expected = 'bark'
        self.assertEqual(actual, expected)


    def test_cat(self):
        actual = animal.cat()
        expected = 'meow'
        self.assertEqual(actual, expected)


    def test_rabbit(self):
        actual = animal.rabbit()
        expected = 'squeak'
        self.assertEqual(actual, expected)



    def test_lion(self):
        actual = animal.lion()
        expected = 'roar'
        self.assertEqual(actual, expected)



    def test_goat(self):
        actual = animal.goat()
        expected = 'bleat'
        self.assertEqual(actual, expected)



    def test_snake(self):
        actual = animal.snake()
        expected = 'hiss'
        self.assertEqual(actual, expected)




if __name__ == '__main__':
    unittest.main()
