#import all needed modules here
import unittest
from app import interpret_score

#write all your tests below this line
class TestHabitScore(unittest.TestCase):
    def test_interpret_score(self):
        self.assertEqual(interpret_score(13), "high")
        self.assertEqual(interpret_score(7), "moderate")
        self.assertEqual(interpret_score(3), "low")


#write your test suite here, in the main() function
def main():
    #call all your tets here, one on each line
    print("Starting tests suite...")
    
#please do not change the lines below
if __name__ == "__main__":
    unittest.main()
