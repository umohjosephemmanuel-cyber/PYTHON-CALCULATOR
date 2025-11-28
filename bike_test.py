import unittest
import bike

class MyTestCase(unittest.TestCase):

    def test_bike_can_be_turned_on(self):
        actual = bike.bike_can_be_turned_on()
        expected = 0
        self.assertEqual(actual, expected)


    def test_bike_can_be_turned_off(self):
        actual = bike.bike_can_be_turned_off()
        expected = 0
        self.assertEqual(actual, expected)


    def test_gear_accelerates_by_one(self):
        actual = bike.gear_accelerates_by_one(15,1)
        expected = 16
        self.assertEqual(actual, expected)


    def test_gear_accelerates_by_two(self):
        actual = bike.gear_accelerates_by_two(24,2)
        expected = 26
        self.assertEqual(actual, expected)


    def test_gear_accelerates_by_three(self):
        actual = bike.gear_accelerates_by_three(35, 3)
        expected = 38
        self.assertEqual(actual, expected)


    def test_addition_accelerated_4(self):
        actual = bike.gear_accelerates_by_four(44, 4)
        expected = 48
        self.assertEqual(actual, expected)


    def test_subtraction_decelerated(self):
        actual = bike.gear_decelerates_by_one(15, 1)
        expected = 14
        self.assertEqual(actual, expected)


    def test_subtraction_decelerated_2(self):
        actual = bike.gear_decelerates_by_two(24, 2)
        expected = 22
        self.assertEqual(actual, expected)


    def test_subtraction_decelerated_3(self):
        actual = bike.gear_decelerates_by_three(35, 3)
        expected = 32
        self.assertEqual(actual, expected)


    def test_gear_decelerates_by_four(self):
        actual = bike.gear_decelerates_by_four(44, 4)
        expected = 40
        self.assertEqual(actual, expected)


    def test_gear_one_speed_limit(self):
        actual = bike.gear_one_speed_limit(0, 20)
        expected = 20
        self.assertEqual(actual, expected)


    def test_gear_two_speed_limit(self):
        actual = bike.gear_two_speed_limit(21, 9)
        expected = 30
        self.assertEqual(actual, expected)


    def test_gear_three_speed_limit(self):
        actual = bike.gear_three_speed_limit(31, 9)
        expected = 40
        self.assertEqual(actual, expected)


    def test_gear_four_speed_limit(self):
        actual = bike.gear_four_speed_limit(41, 19)
        expected = 60
        self.assertEqual(actual, expected)



