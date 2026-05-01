"""
Expense module - Core data structure for expenses
"""

from datetime import datetime
from typing import Optional
import re


class Expense:
    """Represents a single expense with validation"""
    
    # Valid expense categories
    VALID_CATEGORIES = {
        'Food', 'Transport', 'Entertainment', 'Bills',
        'Healthcare', 'Shopping', 'Education', 'Utilities',
        'Other'
    }
    
    def __init__(
        self,
        date: str,
        amount: float,
        category: str,
        description: str,
        expense_id: Optional[int] = None
    ):
        """
        Initialize an Expense object
        
        Args:
            date: Date in YYYY-MM-DD format
            amount: Expense amount (positive number)
            category: One of VALID_CATEGORIES
            description: Brief description of expense
            expense_id: Unique identifier (auto-generated if None)
        
        Raises:
            ValueError: If validation fails
        """
        self.date = self._validate_date(date)
        self.amount = self._validate_amount(amount)
        self.category = self._validate_category(category)
        self.description = self._validate_description(description)
        self.expense_id = expense_id or self._generate_id()
    
    @staticmethod
    def _validate_date(date: str) -> str:
        """Validate date format YYYY-MM-DD"""
        try:
            datetime.strptime(date, '%Y-%m-%d')
            return date
        except ValueError:
            raise ValueError(f"Invalid date format: {date}. Use YYYY-MM-DD")
    
    @staticmethod
    def _validate_amount(amount: float) -> float:
        """Validate amount is positive number"""
        try:
            amount_float = float(amount)
            if amount_float <= 0:
                raise ValueError("Amount must be greater than 0")
            return round(amount_float, 2)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid amount: {amount}. Must be a positive number")
    
    @staticmethod
    def _validate_category(category: str) -> str:
        """Validate category is in VALID_CATEGORIES"""
        if category not in Expense.VALID_CATEGORIES:
            valid = ', '.join(sorted(Expense.VALID_CATEGORIES))
            raise ValueError(
                f"Invalid category: {category}. "
                f"Valid categories: {valid}"
            )
        return category
    
    @staticmethod
    def _validate_description(description: str) -> str:
        """Validate description is non-empty and reasonable length"""
        if not description or not isinstance(description, str):
            raise ValueError("Description cannot be empty")
        
        description = description.strip()
        if len(description) > 200:
            raise ValueError("Description too long (max 200 characters)")
        if len(description) < 3:
            raise ValueError("Description too short (min 3 characters)")
        
        return description
    
    @staticmethod
    def _generate_id() -> int:
        """Generate unique ID based on timestamp"""
        return int(datetime.now().timestamp() * 1000)
    
    def to_dict(self) -> dict:
        """Convert expense to dictionary"""
        return {
            'id': self.expense_id,
            'date': self.date,
            'amount': self.amount,
            'category': self.category,
            'description': self.description
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Expense':
        """Create Expense from dictionary"""
        return cls(
            date=data['date'],
            amount=data['amount'],
            category=data['category'],
            description=data['description'],
            expense_id=data.get('id')
        )
    
    def __str__(self) -> str:
        """String representation"""
        return (
            f"ID: {self.expense_id} | "
            f"{self.date} | "
            f"₹{self.amount:,.2f} | "
            f"{self.category} | "
            f"{self.description}"
        )
    
    def __repr__(self) -> str:
        """Developer representation"""
        return (
            f"Expense(date='{self.date}', "
            f"amount={self.amount}, "
            f"category='{self.category}', "
            f"description='{self.description}', "
            f"id={self.expense_id})"
        )
    
    def __eq__(self, other) -> bool:
        """Check equality by ID"""
        if isinstance(other, Expense):
            return self.expense_id == other.expense_id
        return False