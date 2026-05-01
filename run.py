"""
Entry point for the Finance Tracker application
"""

from finance_tracker.main import FinanceTracker
from finance_tracker.file_handler import FileHandler

def main():
    """Main entry point"""
    # Ensure directories exist
    FileHandler.ensure_directories()

    # Create and run tracker
    tracker = FinanceTracker()
    tracker.run()

if __name__ == '__main__':
    main()