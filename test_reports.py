"""
Unit tests for ReportGenerator class
"""

import unittest
from finance_tracker.expense import Expense
from finance_tracker.reports import ReportGenerator


class TestReportGenerator(unittest.TestCase):
    """Test cases for ReportGenerator"""
    
    def setUp(self):
        """Set up test data"""
        self.expenses = [
            Expense('2024-01-15', 100, 'Food', 'Lunch'),
            Expense('2024-01-20', 200, 'Transport', 'Taxi'),
            Expense('2024-02-10', 150, 'Food', 'Dinner'),
        ]
    
    def test_category_breakdown(self):
        """Test category breakdown report"""
        report = ReportGenerator.generate_category_breakdown(self.expenses)
        self.assertIn('CATEGORY-WISE BREAKDOWN', report)
        self.assertIn('Food', report)
    
    def test_monthly_report(self):
        """Test monthly report generation"""
        report = ReportGenerator.generate_monthly_report(self.expenses, 2024, 1)
        self.assertIn('MONTHLY REPORT', report)
    
    def test_statistics(self):
        """Test statistics generation"""
        report = ReportGenerator.generate_statistics(self.expenses)
        self.assertIn('STATISTICAL ANALYSIS', report)
    
    def test_empty_expenses(self):
        """Test with no expenses"""
        report = ReportGenerator.generate_category_breakdown([])
        self.assertIn('No expenses', report)


if __name__ == '__main__':
    unittest.main()