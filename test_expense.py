"""
Unit tests for Expense class
"""

import unittest
from finance_tracker.expense import Expense


class TestExpense(unittest.TestCase):
    """Test cases for Expense class"""
    
    def test_valid_expense_creation(self):
        """Test creating a valid expense"""
        expense = Expense(
            date='2024-01-15',
            amount=500.50,
            category='Food',
            description='Lunch at restaurant'
        )
        self.assertEqual(expense.amount, 500.50)
        self.assertEqual(expense.category, 'Food')
    
    def test_invalid_date_format(self):
        """Test invalid date format"""
        with self.assertRaises(ValueError):
            Expense(
                date='15-01-2024',
                amount=100,
                category='Food',
                description='Test'
            )
    
    def test_invalid_amount(self):
        """Test invalid amount"""
        with self.assertRaises(ValueError):
            Expense(
                date='2024-01-15',
                amount=-100,
                category='Food',
                description='Test'
            )
    
    def test_invalid_category(self):
        """Test invalid category"""
        with self.assertRaises(ValueError):
            Expense(
                date='2024-01-15',
                amount=100,
                category='InvalidCategory',
                description='Test'
            )
    
    def test_short_description(self):
        """Test description too short"""
        with self.assertRaises(ValueError):
            Expense(
                date='2024-01-15',
                amount=100,
                category='Food',
                description='ab'
            )
    
    def test_to_dict(self):
        """Test conversion to dictionary"""
        expense = Expense(
            date='2024-01-15',
            amount=100,
            category='Food',
            description='Test expense'
        )
        exp_dict = expense.to_dict()
        self.assertEqual(exp_dict['amount'], 100)
        self.assertEqual(exp_dict['date'], '2024-01-15')
    
    def test_from_dict(self):
        """Test creation from dictionary"""
        exp_dict = {
            'date': '2024-01-15',
            'amount': 100,
            'category': 'Food',
            'description': 'Test'
        }
        expense = Expense.from_dict(exp_dict)
        self.assertEqual(expense.amount, 100)


if __name__ == '__main__':
    unittest.main()