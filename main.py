"""
Main application module - Finance Tracker
"""

from datetime import datetime
from typing import Optional
from .expense import Expense
from .expense_manager import ExpenseManager
from .file_handler import FileHandler
from .reports import ReportGenerator
from .utils import InputValidator, CurrencyFormatter, print_header, print_section, clear_screen


class FinanceTracker:
    """Main Finance Tracker application"""
    
    def __init__(self):
        """Initialize the finance tracker"""
        self.manager = ExpenseManager()
        self.budgets = {}
        self.load_data()
    
    def load_data(self):
        """Load expenses and budgets from files"""
        expenses_data = FileHandler.load_expenses()
        self.manager.load_from_list(expenses_data)
        
        self.budgets = FileHandler.load_budgets()
    
    def save_data(self) -> bool:
        """Save expenses and budgets to files"""
        success = True
        
        # Save expenses
        expenses_list = [e.to_dict() for e in self.manager.get_all_expenses()]
        if not FileHandler.save_expenses(expenses_list):
            success = False
        
        # Save budgets
        if not FileHandler.save_budgets(self.budgets):
            success = False
        
        if success:
            print("\n✓ Data saved successfully!")
        else:
            print("\n✗ Error saving data. Please try again.")
        
        return success
    
    def run(self):
        """Main application loop"""
        print_header("PERSONAL FINANCE TRACKER")
        print("Type 'help' in menu for assistance\n")
        
        while True:
            self._display_menu()
            choice = input("\nEnter your choice: ").strip().lower()
            
            if choice == '1':
                self.add_expense()
            elif choice == '2':
                self.view_expenses()
            elif choice == '3':
                self.search_expenses()
            elif choice == '4':
                self.generate_monthly_report()
            elif choice == '5':
                self.view_category_breakdown()
            elif choice == '6':
                self.manage_budget()
            elif choice == '7':
                self.export_data()
            elif choice == '8':
                self.view_statistics()
            elif choice == '9':
                self.manage_backups()
            elif choice == '0':
                self.exit_application()
                break
            elif choice == 'help':
                self.show_help()
            else:
                print("Invalid choice! Please enter 0-9.")
            
            input("\nPress Enter to continue...")
    
    def _display_menu(self):
        """Display main menu"""
        clear_screen()
        print_header("MAIN MENU")
        print("\n1. Add New Expense")
        print("2. View All Expenses")
        print("3. Search Expenses")
        print("4. Generate Monthly Report")
        print("5. View Category Breakdown")
        print("6. Manage Budget")
        print("7. Export Data")
        print("8. View Statistics")
        print("9. Backup & Restore")
        print("0. Exit")
        print("\n" + "=" * 60)
    
    def add_expense(self):
        """Add a new expense"""
        clear_screen()
        print_header("ADD NEW EXPENSE")
        
        try:
            # Get input from user
            date = InputValidator.get_valid_date()
            amount = InputValidator.get_valid_amount()
            category = InputValidator.get_valid_category()
            description = InputValidator.get_valid_description()
            
            # Create and add expense
            expense = Expense(
                date=date,
                amount=amount,
                category=category,
                description=description
            )
            
            self.manager.add_expense(expense)
            self.save_data()
            
            print("\n✓ Expense added successfully!")
            print(f"  {expense}")
        
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        except Exception as e:
            print(f"\n✗ Unexpected error: {e}")
    
    def view_expenses(self):
        """View all expenses"""
        clear_screen()
        print_header("ALL EXPENSES")
        
        expenses = self.manager.get_all_expenses()
        
        if not expenses:
            print("\nNo expenses recorded yet.")
            return
        
        print(ReportGenerator.generate_expense_list(expenses))
    
    def search_expenses(self):
        """Search expenses with various filters"""
        clear_screen()
        print_header("SEARCH EXPENSES")
        
        print("\n1. Search by Category")
        print("2. Search by Date Range")
        print("3. Search by Description")
        print("4. Search by Amount Range")
        
        choice = input("\nSelect search type (1-4): ").strip()
        
        if choice == '1':
            category = InputValidator.get_valid_category()
            results = self.manager.search_by_category(category)
            print(f"\nExpenses in '{category}':")
        
        elif choice == '2':
            print("\nEnter date range:")
            start_date = InputValidator.get_valid_date()
            end_date = InputValidator.get_valid_date()
            results = self.manager.search_by_date_range(start_date, end_date)
            print(f"\nExpenses from {start_date} to {end_date}:")
        
        elif choice == '3':
            keyword = input("Enter keyword: ").strip()
            results = self.manager.search_by_description(keyword)
            print(f"\nExpenses matching '{keyword}':")
        
        elif choice == '4':
            try:
                min_amt = float(input("Enter minimum amount: ₹"))
                max_amt = float(input("Enter maximum amount: ₹"))
                results = self.manager.search_by_amount_range(min_amt, max_amt)
                print(f"\nExpenses between ₹{min_amt} and ₹{max_amt}:")
            except ValueError:
                print("Invalid amount entered")
                return
        
        else:
            print("Invalid choice")
            return
        
        if results:
            print(ReportGenerator.generate_expense_list(results))
        else:
            print("\nNo matching expenses found.")
    
    def generate_monthly_report(self):
        """Generate and display monthly report"""
        clear_screen()
        print_header("MONTHLY REPORT")
        
        year, month = InputValidator.get_valid_month_year()
        
        report = ReportGenerator.generate_monthly_report(
            self.manager.get_all_expenses(),
            year,
            month
        )
        print(report)
    
    def view_category_breakdown(self):
        """View category-wise breakdown"""
        clear_screen()
        print_header("CATEGORY BREAKDOWN")
        
        expenses = self.manager.get_all_expenses()
        
        if not expenses:
            print("\nNo expenses to analyze.")
            return
        
        breakdown = ReportGenerator.generate_category_breakdown(expenses)
        print(breakdown)
        
        # Show chart
        categories = self.manager.get_category_totals(expenses)
        chart = ReportGenerator.create_simple_chart(categories)
        print(chart)
    
    def manage_budget(self):
        """Manage budget settings"""
        clear_screen()
        print_header("BUDGET MANAGEMENT")
        
        print("\n1. Set Budget for Category")
        print("2. View Budget Status")
        print("3. Remove Budget")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == '1':
            category = InputValidator.get_valid_category()
            amount = InputValidator.get_valid_amount()
            self.budgets[category] = amount
            self.save_data()
            print(f"\n✓ Budget set for {category}: {CurrencyFormatter.format_amount(amount)}")
        
        elif choice == '2':
            self._display_budget_status()
        
        elif choice == '3':
            if not self.budgets:
                print("\nNo budgets set.")
                return
            
            category = InputValidator.get_valid_category()
            if category in self.budgets:
                del self.budgets[category]
                self.save_data()
                print(f"\n✓ Budget removed for {category}")
            else:
                print(f"\nNo budget set for {category}")
    
    def _display_budget_status(self):
        """Display budget status vs actual spending"""
        if not self.budgets:
            print("\nNo budgets set.")
            return
        
        print("\n" + "=" * 60)
        print("BUDGET STATUS")
        print("=" * 60)
        print(f"{'Category':<15} {'Budget':>15} {'Spent':>15} {'Remaining':>15}\n")
        
        for category in sorted(self.budgets.keys()):
            budget = self.budgets[category]
            expenses = self.manager.search_by_category(category)
            spent = sum(e.amount for e in expenses)
            remaining = budget - spent
            
            status = "✓" if remaining >= 0 else "✗"
            
            print(
                f"{category:<15} "
                f"₹{budget:>13,.2f} "
                f"₹{spent:>13,.2f} "
                f"₹{remaining:>13,.2f} {status}\n"
            )
    
    def export_data(self):
        """Export data to different formats"""
        clear_screen()
        print_header("EXPORT DATA")
        
        expenses = self.manager.get_all_expenses()
        
        if not expenses:
            print("\nNo expenses to export.")
            return
        
        print("\n1. Export to CSV")
        print("2. Export Monthly Report as Text")
        
        choice = input("\nSelect format (1-2): ").strip()
        
        if choice == '1':
            expenses_list = [e.to_dict() for e in expenses]
            filepath = FileHandler.export_to_csv(expenses_list)
            if filepath:
                print(f"\n✓ Data exported to: {filepath}")
        
        elif choice == '2':
            year, month = InputValidator.get_valid_month_year()
            report = ReportGenerator.generate_monthly_report(expenses, year, month)
            
            filename = f"report_{year}_{month:02d}.txt"
            try:
                with open(f"data/exports/{filename}", 'w') as f:
                    f.write(report)
                print(f"\n✓ Report saved to: data/exports/{filename}")
            except Exception as e:
                print(f"\n✗ Error saving report: {e}")
    
    def view_statistics(self):
        """View financial statistics"""
        clear_screen()
        print_header("FINANCIAL STATISTICS")
        
        expenses = self.manager.get_all_expenses()
        
        if not expenses:
            print("\nNo expenses to analyze.")
            return
        
        # Overall statistics
        print(ReportGenerator.generate_statistics(expenses))
        
        # Trend analysis
        if len(expenses) > 1:
            print(ReportGenerator.generate_trend_analysis(expenses))
    
    def manage_backups(self):
        """Manage backups and data recovery"""
        clear_screen()
        print_header("BACKUP & RESTORE")
        
        print("\n1. Create Manual Backup")
        print("2. List Available Backups")
        print("3. Restore from Backup")
        print("4. Delete Backup")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == '1':
            backup_path = FileHandler.create_manual_backup()
            if backup_path:
                print(f"\n✓ Backup created successfully!")
        
        elif choice == '2':
            backups = FileHandler.list_backups()
            if backups:
                print("\nAvailable backups:")
                for i, backup in enumerate(backups, 1):
                    print(f"  {i}. {backup}")
            else:
                print("\nNo backups found.")
        
        elif choice == '3':
            backups = FileHandler.list_backups()
            if not backups:
                print("\nNo backups available.")
                return
            
            print("\nAvailable backups:")
            for i, backup in enumerate(backups, 1):
                print(f"  {i}. {backup}")
            
            try:
                choice = int(input("\nSelect backup to restore (number): ")) - 1
                if 0 <= choice < len(backups):
                    if FileHandler.restore_from_backup(backups[choice]):
                        self.load_data()
                        print("\n✓ Data restored successfully!")
            except ValueError:
                print("Invalid selection")
        
        elif choice == '4':
            backups = FileHandler.list_backups()
            if not backups:
                print("\nNo backups available.")
                return
            
            print("\nAvailable backups:")
            for i, backup in enumerate(backups, 1):
                print(f"  {i}. {backup}")
            
            try:
                choice = int(input("\nSelect backup to delete (number): ")) - 1
                if 0 <= choice < len(backups):
                    if InputValidator.get_yes_no("Are you sure?"):
                        FileHandler.delete_backup(backups[choice])
                        print("\n✓ Backup deleted!")
            except ValueError:
                print("Invalid selection")
    
    def show_help(self):
        """Display help information"""
        clear_screen()
        print_header("HELP & INSTRUCTIONS")
        
        help_text = """
1. ADD NEW EXPENSE
   - Enter date (YYYY-MM-DD format) or leave blank for today
   - Enter amount as a positive number
   - Select from available categories
   - Provide a description (3-200 characters)

2. VIEW ALL EXPENSES
   - Displays all recorded expenses in tabular format
   - Sorted by date (newest first)

3. SEARCH EXPENSES
   - Search by category, date range, keyword, or amount
   - Multiple search options available

4. MONTHLY REPORT
   - Get detailed breakdown for a specific month
   - Shows totals and category-wise split

5. CATEGORY BREAKDOWN
   - View spending by category across all time
   - Includes visual chart representation

6. BUDGET MANAGEMENT
   - Set monthly budgets for categories
   - Track spending against budget
   - Get alerts when budget is exceeded

7. EXPORT DATA
   - Export to CSV for spreadsheet use
   - Save reports as text files

8. STATISTICS
   - View overall spending statistics
   - See spending trends over time

9. BACKUP & RESTORE
   - Automatic backups on every save
   - Manual backups on demand
   - Restore from previous backups if needed

TIPS:
   - Use consistent category names
   - Enter descriptions clearly for easy searching
   - Backup regularly for data safety
   - Review monthly reports for insights
"""
        
        print(help_text)
    
    def exit_application(self):
        """Exit the application"""
        print_header("EXIT")
        
        if InputValidator.get_yes_no("Save changes before exiting?"):
            self.save_data()
        
        print("\n" + "=" * 60)
        print("Thank you for using Personal Finance Tracker!")
        print("=" * 60)