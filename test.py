import unittest

from main import add


class TestAdd(unittest.TestCase):
    def test_add_positive_numbers(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_add_with_zero(self) -> None:
        self.assertEqual(add(0, 7), 7)

    def test_add_negative_numbers(self) -> None:
        self.assertEqual(add(-2, -3), -5)


if __name__ == "__main__":
    unittest.main()
