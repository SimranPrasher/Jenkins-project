import unittest
from app import message

class TestApp(unittest.TestCase):
    def test_message(self):
        self.assertIn("Hello", message())
