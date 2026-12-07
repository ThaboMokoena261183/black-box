# test_blackbox.py
"""
Tests for black-box module.
"""

import unittest
from blackbox import black-box

class Testblack-box(unittest.TestCase):
    """Test cases for black-box class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = black-box()
        self.assertIsInstance(instance, black-box)
        
    def test_run_method(self):
        """Test the run method."""
        instance = black-box()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
