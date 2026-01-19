import unittest
from app import interpret_score

class TestHabitScore(unittest.TestCase):
    def test_interpret_score(self):
        self.assertEqual(interpret_score(13), "high")
        self.assertEqual(interpret_score(7), "moderate")
        self.assertEqual(interpret_score(3), "low")
    
if __name__ == "__main__":
    unittest.main()
