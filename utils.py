"""
Utility functions for the finance tracker
"""

from datetime import datetime
from typing import Optional


class InputValidator:
    """Utilities for validating user input"""
    
    @staticmethod
    def get_valid_date() -> str:
        """Get valid date from user"""
        while True:
            date_str = input("Enter date (YYYY-MM-DD) [Leave blank for today]: ").strip()
            
            if not date_str:
                return datetime.now().strftime('%Y-%m-%d')
            
            try:
                datetime.strptime(date_str, '%Y-%m-%d')
                return date_str
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD")
    
    @staticmethod
    def get_valid_amount() -> float:
        """Get valid amount from user"""
        while True:
            try:
                amount = float(input("Enter amount: ₹"))
                if amount <= 0:
                    print("Amount must be greater than 0")
                    continue
                return round(amount, 2)
            except ValueError:
                print("Invalid amount. Please enter a number")
    
    @staticmethod
    def get_valid_category() -> str:
        """Get valid category from user"""
        from .expense import Expense
        
        categories = sorted(Expense.VALID_CATEGORIES)
        
        print("\nAvailable categories:")
        for i, cat in enumerate(categories, 1):
            print(f"  {i}. {cat}")
        
        while True:
            try:
                choice = int(input("\nSelect category (number): "))
                if 1 <= choice <= len(categories):
                    return categories[choice - 1]
                print("Invalid selection. Please try again")
            except ValueError:
                print("Invalid input. Please enter a number")
    
    @staticmethod
    def get_valid_description() -> str:
        """Get valid description from user"""
        while True:
            description = input("Enter description: ").strip()
            try:
                from .expense import Expense
                Expense._validate_description(description)
                return description
            except ValueError as e:
                print(f"Invalid: {e}")
    
    @staticmethod
    def get_valid_month_year() -> tuple:
        """Get valid month and year from user"""
        while True:
            try:
                month_str = input("Enter month (1-12): ").strip()
                year_str = input("Enter year (YYYY): ").strip()
                
                month = int(month_str)
                year = int(year_str)
                
                if not (1 <= month <= 12):
                    print("Month must be between 1 and 12")
                    continue
                
                if year < 2000 or year > datetime.now().year:
                    print(f"Year must be between 2000 and {datetime.now().year}")
                    continue
                
                return year, month
            
            except ValueError:
                print("Invalid input. Please enter numbers only")
    
    @staticmethod
    def get_yes_no(prompt: str) -> bool:
        """Get yes/no confirmation from user"""
        while True:
            response = input(f"{prompt} (yes/no): ").strip().lower()
            if response in ['yes', 'y']:
                return True
            elif response in ['no', 'n']:
                return False
            else:
                print("Please enter 'yes' or 'no'")


class CurrencyFormatter:
    """Format currency values"""
    
    @staticmethod
    def format_amount(amount: float) -> str:
        """Format amount as currency"""
        return f"₹{amount:,.2f}"
    
    @staticmethod
    def format_percentage(value: float, total: float) -> str:
        """Format as percentage"""
        if total == 0:
            return "0.0%"
        return f"{(value/total)*100:.1f}%"


def clear_screen():
    """Clear terminal screen"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title: str):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f" {title.center(58)} ")
    print("=" * 60)


def print_separator():
    """Print separator line"""
    print("-" * 60)


def print_section(title: str):
    """Print section header"""
    print(f"\n--- {title} ---")