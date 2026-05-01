"""
Unit tests for FileHandler class
"""

import unittest
import json
from pathlib import Path
from finance_tracker.file_handler import FileHandler


class TestFileHandler(unittest.TestCase):
    """Test cases for FileHandler"""
    
    def setUp(self):
        """Set up test environment"""
        FileHandler.ensure_directories()
    
    def test_save_and_load_expenses(self):
        """Test saving and loading expenses"""
        test_data = [
            {'id': 1, 'date': '2024-01-15', 'amount': 100, 'category': 'Food', 'description': 'Test'}
        ]
        
        FileHandler.save_expenses(test_data)
        loaded = FileHandler.load_expenses()
        
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]['amount'], 100)
    
    def test_export_to_csv(self):
        """Test CSV export"""
        test_data = [
            {'id': 1, 'date': '2024-01-15', 'amount': 100, 'category': 'Food', 'description': 'Test'}
        ]
        
        filepath = FileHandler.export_to_csv(test_data, 'test_export')
        self.assertTrue(Path(filepath).exists())
    
    def test_backup_creation(self):
        """Test backup creation"""
        backup_path = FileHandler.create_manual_backup('test_backup')
        self.assertTrue(Path(backup_path).exists())


if __name__ == '__main__':
    unittest.main()