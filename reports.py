"""
Reports module - Generate financial reports and visualizations
"""

from typing import List, Dict, Optional
from datetime import datetime
from collections import defaultdict


class ReportGenerator:
    """Generate various financial reports and statistics"""
    
    @staticmethod
    def generate_monthly_report(
        expenses: List,
        year: int,
        month: int
    ) -> str:
        """
        Generate a monthly expense report
        
        Args:
            expenses: List of Expense objects
            year: Year (YYYY)
            month: Month (1-12)
        
        Returns:
            Formatted report string
        """
        month_expenses = [
            e for e in expenses
            if datetime.strptime(e.date, '%Y-%m-%d').year == year
            and datetime.strptime(e.date, '%Y-%m-%d').month == month
        ]
        
        if not month_expenses:
            return f"\nNo expenses found for {month}/{year}\n"
        
        total = sum(e.amount for e in month_expenses)
        avg = total / len(month_expenses)
        
        # Get category breakdown
        categories = defaultdict(float)
        for expense in month_expenses:
            categories[expense.category] += expense.amount
        
        report = f"\n{'='*60}\n"
        report += f"MONTHLY REPORT: {month}/{year}\n"
        report += f"{'='*60}\n\n"
        report += f"Total Expenses: ₹{total:,.2f}\n"
        report += f"Number of Expenses: {len(month_expenses)}\n"
        report += f"Average Expense: ₹{avg:,.2f}\n"
        report += f"\n{'Category Breakdown:':^60}\n"
        report += f"{'-'*60}\n"
        
        for category in sorted(categories.keys()):
            amount = categories[category]
            percentage = (amount / total) * 100
            report += f"{category:<20} ₹{amount:>10,.2f}  ({percentage:>5.1f}%)\n"
        
        report += f"{'-'*60}\n"
        report += f"{'TOTAL':<20} ₹{total:>10,.2f}  (100.0%)\n"
        report += f"{'='*60}\n"
        
        return report
    
    @staticmethod
    def generate_category_breakdown(expenses: List) -> str:
        """Generate category-wise expense breakdown"""
        if not expenses:
            return "\nNo expenses to analyze.\n"
        
        categories = defaultdict(lambda: {'count': 0, 'total': 0})
        
        for expense in expenses:
            categories[expense.category]['count'] += 1
            categories[expense.category]['total'] += expense.amount
        
        total_amount = sum(e.amount for e in expenses)
        
        report = f"\n{'='*60}\n"
        report += "CATEGORY-WISE BREAKDOWN\n"
        report += f"{'='*60}\n\n"
        report += f"{'Category':<15} {'Count':>8} {'Amount':>15} {'Percentage':>12}\n"
        report += f"{'-'*60}\n"
        
        for category in sorted(categories.keys()):
            data = categories[category]
            percentage = (data['total'] / total_amount) * 100
            report += (
                f"{category:<15} {data['count']:>8} "
                f"₹{data['total']:>13,.2f} {percentage:>11.1f}%\n"
            )
        
        report += f"{'-'*60}\n"
        report += (
            f"{'TOTAL':<15} {len(expenses):>8} "
            f"₹{total_amount:>13,.2f} {'100.0%':>11}\n"
        )
        report += f"{'='*60}\n"
        
        return report
    
    @staticmethod
    def generate_statistics(expenses: List) -> str:
        """Generate statistical analysis of expenses"""
        if not expenses:
            return "\nNo expenses to analyze.\n"
        
        amounts = [e.amount for e in expenses]
        amounts.sort()
        
        total = sum(amounts)
        count = len(amounts)
        average = total / count
        median = amounts[count // 2] if count % 2 == 1 else (
            amounts[count // 2 - 1] + amounts[count // 2]
        ) / 2
        min_expense = min(amounts)
        max_expense = max(amounts)
        
        # Calculate standard deviation
        variance = sum((x - average) ** 2 for x in amounts) / count
        std_dev = variance ** 0.5
        
        report = f"\n{'='*60}\n"
        report += "STATISTICAL ANALYSIS\n"
        report += f"{'='*60}\n\n"
        report += f"Total Expenses: ₹{total:,.2f}\n"
        report += f"Number of Expenses: {count}\n"
        report += f"Average: ₹{average:,.2f}\n"
        report += f"Median: ₹{median:,.2f}\n"
        report += f"Minimum: ₹{min_expense:,.2f}\n"
        report += f"Maximum: ₹{max_expense:,.2f}\n"
        report += f"Standard Deviation: ₹{std_dev:,.2f}\n"
        report += f"{'='*60}\n"
        
        return report
    
    @staticmethod
    def generate_trend_analysis(expenses: List) -> str:
        """Analyze spending trends over time"""
        if not expenses:
            return "\nNo expenses to analyze.\n"
        
        # Group by month
        monthly_data = defaultdict(float)
        for expense in expenses:
            date = expense.date[:7]  # YYYY-MM
            monthly_data[date] += expense.amount
        
        if not monthly_data:
            return "\nInsufficient data for trend analysis.\n"
        
        months = sorted(monthly_data.keys())
        values = [monthly_data[m] for m in months]
        
        report = f"\n{'='*60}\n"
        report += "SPENDING TREND ANALYSIS\n"
        report += f"{'='*60}\n\n"
        report += f"{'Month':<15} {'Amount':>20} {'Trend':>15}\n"
        report += f"{'-'*60}\n"
        
        for i, month in enumerate(months):
            amount = monthly_data[month]
            
            if i == 0:
                trend = "---"
            else:
                prev_amount = values[i - 1]
                change = ((amount - prev_amount) / prev_amount) * 100
                trend = f"{'↑' if change > 0 else '↓'} {abs(change):.1f}%"
            
            report += f"{month:<15} ₹{amount:>18,.2f} {trend:>15}\n"
        
        report += f"{'-'*60}\n"
        report += f"Average Monthly Spend: ₹{sum(values)/len(values):,.2f}\n"
        report += f"{'='*60}\n"
        
        return report
    
    @staticmethod
    def generate_expense_list(expenses: List, limit: Optional[int] = None) -> str:
        """Generate formatted list of expenses"""
        if not expenses:
            return "\nNo expenses to display.\n"
        
        display_list = expenses[:limit] if limit else expenses
        
        report = f"\n{'='*80}\n"
        report += "EXPENSE LIST\n"
        report += f"{'='*80}\n\n"
        report += (
            f"{'Date':<12} {'Category':<15} {'Description':<25} "
            f"{'Amount':>15}\n"
        )
        report += f"{'-'*80}\n"
        
        for expense in display_list:
            desc = (
                expense.description[:22] + "..."
                if len(expense.description) > 22
                else expense.description
            )
            report += (
                f"{expense.date:<12} {expense.category:<15} "
                f"{desc:<25} ₹{expense.amount:>13,.2f}\n"
            )
        
        report += f"{'-'*80}\n"
        report += f"Total: ₹{sum(e.amount for e in display_list):,.2f}\n"
        
        if limit and len(expenses) > limit:
            report += f"(Showing {limit} of {len(expenses)} expenses)\n"
        
        report += f"{'='*80}\n"
        
        return report
    
    @staticmethod
    def create_simple_chart(categories: Dict[str, float]) -> str:
        """Create simple text-based bar chart"""
        if not categories:
            return "\nNo data to chart.\n"
        
        max_amount = max(categories.values())
        max_bar_length = 30
        
        chart = f"\n{'='*50}\n"
        chart += "CATEGORY SPENDING CHART\n"
        chart += f"{'='*50}\n\n"
        
        for category in sorted(categories.keys()):
            amount = categories[category]
            bar_length = int((amount / max_amount) * max_bar_length)
            bar = "█" * bar_length
            chart += f"{category:<12} {bar:<30} ₹{amount:,.2f}\n"
        
        chart += f"\n{'='*50}\n"
        return chart