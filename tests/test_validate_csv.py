import unittest
from pathlib import Path
from scripts.validate_csv import validate_csv


class TestCSVValidator(unittest.TestCase):

    def test_valid_csv(self):
        result = validate_csv("data/practice-data.csv")
        self.assertTrue(result)

    def test_missing_file(self):
        result = validate_csv("data/missing.csv")
        self.assertFalse(result)

    def test_invalid_duration(self):
        result = validate_csv("data/invalid-practice-data.csv")
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
