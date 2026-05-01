"""
ExpenseManager module - Manages collections of expenses
"""

from typing import List, Optional, Dict
from datetime import datetime
from .expense import Expense


class ExpenseManager:
    """Manages a collection of expenses with search and filter functionality"""
    
    def __init__(self):
        """Initialize the expense manager"""
        self.expenses: List[Expense] = []
    
    def add_expense(self, expense: Expense) -> bool:
        """
        Add an expense to the collection
        
        Args:
            expense: Expense object to add
        
        Returns:
            True if added successfully
        """
        if not isinstance(expense, Expense):
            raise TypeError("Must be an Expense object")
        
        self.expenses.append(expense)
        # Sort by date for consistent ordering
        self.expenses.sort(key=lambda x: x.date, reverse=True)
        return True
    
    def remove_expense(self, expense_id: int) -> bool:
        """
        Remove expense by ID
        
        Args:
            expense_id: ID of expense to remove
        
        Returns:
            True if removed, False if not found
        """
        initial_len = len(self.expenses)
        self.expenses = [e for e in self.expenses if e.expense_id != expense_id]
        return len(self.expenses) < initial_len
    
    def get_expense(self, expense_id: int) -> Optional[Expense]:
        """Get expense by ID"""
        for expense in self.expenses:
            if expense.expense_id == expense_id:
                return expense
        return None
    
    def update_expense(self, expense_id: int, **kwargs) -> bool:
        """
        Update expense attributes
        
        Args:
            expense_id: ID of expense to update
            **kwargs: Attributes to update (date, amount, category, description)
        
        Returns:
            True if updated, False if not found
        """
        expense = self.get_expense(expense_id)
        if not expense:
            return False
        
        # Validate and update fields
        if 'date' in kwargs:
            expense.date = Expense._validate_date(kwargs['date'])
        if 'amount' in kwargs:
            expense.amount = Expense._validate_amount(kwargs['amount'])
        if 'category' in kwargs:
            expense.category = Expense._validate_category(kwargs['category'])
        if 'description' in kwargs:
            expense.description = Expense._validate_description(kwargs['description'])
        
        return True
    
    def search_by_category(self, category: str) -> List[Expense]:
        """Get all expenses in a category"""
        return [e for e in self.expenses if e.category == category]
    
    def search_by_date_range(
        self,
        start_date: str,
        end_date: str
    ) -> List[Expense]:
        """
        Get expenses within a date range
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
        
        Returns:
            List of matching expenses
        """
        results = []
        for expense in self.expenses:
            if start_date <= expense.date <= end_date:
                results.append(expense)
        return results
    
    def search_by_description(self, keyword: str) -> List[Expense]:
        """Search expenses by description keyword"""
        keyword = keyword.lower()
        return [
            e for e in self.expenses
            if keyword in e.description.lower()
        ]
    
    def search_by_amount_range(
        self,
        min_amount: float,
        max_amount: float
    ) -> List[Expense]:
        """Get expenses within amount range"""
        return [
            e for e in self.expenses
            if min_amount <= e.amount <= max_amount
        ]
    
    def get_expenses_by_month(self, year: int, month: int) -> List[Expense]:
        """Get all expenses for a specific month"""
        return [
            e for e in self.expenses
            if datetime.strptime(e.date, '%Y-%m-%d').year == year
            and datetime.strptime(e.date, '%Y-%m-%d').month == month
        ]
    
    def get_total_amount(self, expenses: Optional[List[Expense]] = None) -> float:
        """Get total amount for expenses list"""
        target = expenses or self.expenses
        return sum(e.amount for e in target)
    
    def get_category_totals(
        self,
        expenses: Optional[List[Expense]] = None
    ) -> Dict[str, float]:
        """Get total amount by category"""
        target = expenses or self.expenses
        totals = {}
        for expense in target:
            totals[expense.category] = totals.get(expense.category, 0) + expense.amount
        return totals
    
    def get_average_expense(
        self,
        expenses: Optional[List[Expense]] = None
    ) -> float:
        """Get average expense amount"""
        target = expenses or self.expenses
        if not target:
            return 0.0
        return self.get_total_amount(target) / len(target)
    
    def get_expense_count(self) -> int:
        """Get total number of expenses"""
        return len(self.expenses)
    
    def clear_all(self) -> None:
        """Clear all expenses (use with caution!)"""
        self.expenses = []
    
    def get_all_expenses(self) -> List[Expense]:
        """Get all expenses"""
        return self.expenses.copy()
    
    def load_from_list(self, expense_list: List[dict]) -> None:
        """Load expenses from list of dictionaries"""
        self.expenses = []
        for exp_dict in expense_list:
            self.add_expense(Expense.from_dict(exp_dict))