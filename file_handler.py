"""
File handling module - Manages data persistence
"""

import json
import csv
import os
import shutil
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path


class FileHandler:
    """Handles file operations for expense data"""
    
    # Default data directories
    DATA_DIR = Path('data')
    BACKUP_DIR = DATA_DIR / 'backup'
    EXPORT_DIR = DATA_DIR / 'exports'
    
    # File paths
    EXPENSES_FILE = DATA_DIR / 'expenses.json'
    BUDGETS_FILE = DATA_DIR / 'budgets.json'
    
    @classmethod
    def ensure_directories(cls) -> None:
        """Create necessary directories if they don't exist"""
        for directory in [cls.DATA_DIR, cls.BACKUP_DIR, cls.EXPORT_DIR]:
            directory.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def save_expenses(cls, expenses_list: List[Dict]) -> bool:
        """
        Save expenses to JSON file
        
        Args:
            expenses_list: List of expense dictionaries
        
        Returns:
            True if saved successfully
        """
        try:
            cls.ensure_directories()
            
            # Create backup before writing
            if cls.EXPENSES_FILE.exists():
                cls._create_backup(cls.EXPENSES_FILE)
            
            with open(cls.EXPENSES_FILE, 'w') as f:
                json.dump(
                    expenses_list,
                    f,
                    indent=2,
                    default=str
                )
            return True
        
        except IOError as e:
            print(f"Error saving expenses: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error while saving: {e}")
            return False
    
    @classmethod
    def load_expenses(cls) -> List[Dict]:
        """
        Load expenses from JSON file
        
        Returns:
            List of expense dictionaries
        """
        try:
            if not cls.EXPENSES_FILE.exists():
                print("No existing expenses file found. Starting fresh.")
                return []
            
            with open(cls.EXPENSES_FILE, 'r') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    print("Warning: Expenses file format error. Starting fresh.")
                    return []
                return data
        
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON: {e}")
            return []
        except IOError as e:
            print(f"Error reading expenses: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error while loading: {e}")
            return []
    
    @classmethod
    def save_budgets(cls, budgets_dict: Dict) -> bool:
        """Save budget data to JSON file"""
        try:
            cls.ensure_directories()
            
            with open(cls.BUDGETS_FILE, 'w') as f:
                json.dump(budgets_dict, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving budgets: {e}")
            return False
    
    @classmethod
    def load_budgets(cls) -> Dict:
        """Load budget data from JSON file"""
        try:
            if not cls.BUDGETS_FILE.exists():
                return {}
            
            with open(cls.BUDGETS_FILE, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading budgets: {e}")
            return {}
    
    @classmethod
    def export_to_csv(
        cls,
        expenses_list: List[Dict],
        filename: Optional[str] = None
    ) -> str:
        """
        Export expenses to CSV file
        
        Args:
            expenses_list: List of expense dictionaries
            filename: Custom filename (without extension)
        
        Returns:
            Path to exported file
        """
        try:
            cls.ensure_directories()
            
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f'expenses_{timestamp}'
            
            filepath = cls.EXPORT_DIR / f'{filename}.csv'
            
            if not expenses_list:
                print("No expenses to export.")
                return ""
            
            with open(filepath, 'w', newline='') as f:
                fieldnames = ['id', 'date', 'amount', 'category', 'description']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                
                writer.writeheader()
                writer.writerows(expenses_list)
            
            print(f"Exported to: {filepath}")
            return str(filepath)
        
        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return ""
    
    @classmethod
    def import_from_csv(cls, filepath: str) -> List[Dict]:
        """
        Import expenses from CSV file
        
        Args:
            filepath: Path to CSV file
        
        Returns:
            List of expense dictionaries
        """
        try:
            if not os.path.exists(filepath):
                print(f"File not found: {filepath}")
                return []
            
            expenses = []
            with open(filepath, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Convert amount to float
                    row['amount'] = float(row['amount'])
                    expenses.append(row)
            
            print(f"Imported {len(expenses)} expenses from {filepath}")
            return expenses
        
        except ValueError as e:
            print(f"Error parsing CSV data: {e}")
            return []
        except Exception as e:
            print(f"Error importing from CSV: {e}")
            return []
    
    @classmethod
    def _create_backup(cls, source_file: Path) -> bool:
        """Create timestamped backup of a file"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_file = cls.BACKUP_DIR / f'{source_file.stem}_{timestamp}.json'
            shutil.copy2(source_file, backup_file)
            return True
        except Exception as e:
            print(f"Error creating backup: {e}")
            return False
    
    @classmethod
    def create_manual_backup(cls, backup_name: Optional[str] = None) -> str:
        """Create manual backup of all data"""
        try:
            cls.ensure_directories()
            
            if not backup_name:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                backup_name = f'backup_{timestamp}'
            
            backup_folder = cls.BACKUP_DIR / backup_name
            backup_folder.mkdir(exist_ok=True)
            
            # Copy expenses file
            if cls.EXPENSES_FILE.exists():
                shutil.copy2(
                    cls.EXPENSES_FILE,
                    backup_folder / 'expenses.json'
                )
            
            # Copy budgets file
            if cls.BUDGETS_FILE.exists():
                shutil.copy2(
                    cls.BUDGETS_FILE,
                    backup_folder / 'budgets.json'
                )
            
            print(f"Backup created at: {backup_folder}")
            return str(backup_folder)
        
        except Exception as e:
            print(f"Error creating backup: {e}")
            return ""
    
    @classmethod
    def restore_from_backup(cls, backup_name: str) -> bool:
        """Restore data from a backup"""
        try:
            backup_folder = cls.BACKUP_DIR / backup_name
            
            if not backup_folder.exists():
                print(f"Backup not found: {backup_name}")
                return False
            
            # Restore expenses
            backup_expenses = backup_folder / 'expenses.json'
            if backup_expenses.exists():
                shutil.copy2(backup_expenses, cls.EXPENSES_FILE)
            
            # Restore budgets
            backup_budgets = backup_folder / 'budgets.json'
            if backup_budgets.exists():
                shutil.copy2(backup_budgets, cls.BUDGETS_FILE)
            
            print(f"Restored from backup: {backup_name}")
            return True
        
        except Exception as e:
            print(f"Error restoring backup: {e}")
            return False
    
    @classmethod
    def list_backups(cls) -> List[str]:
        """List all available backups"""
        try:
            if not cls.BACKUP_DIR.exists():
                return []
            return [d.name for d in cls.BACKUP_DIR.iterdir() if d.is_dir()]
        except Exception as e:
            print(f"Error listing backups: {e}")
            return []
    
    @classmethod
    def delete_backup(cls, backup_name: str) -> bool:
        """Delete a specific backup"""
        try:
            backup_folder = cls.BACKUP_DIR / backup_name
            if backup_folder.exists():
                shutil.rmtree(backup_folder)
                print(f"Backup deleted: {backup_name}")
                return True
            return False
        except Exception as e:
            print(f"Error deleting backup: {e}")
            return False