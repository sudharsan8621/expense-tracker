import sqlite3
from datetime import datetime, date


class Database:
    def __init__(self):
        self.conn = sqlite3.connect('expenses.db')
        self.cursor = self.conn.cursor()
        self.create_tables()
    
    def create_tables(self):
        """Create expenses table if not exists"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                amount REAL NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL
            )
        ''')
        
        # Default categories add
        default_categories = ['Food', 'Transport', 'Shopping', 'Bills', 'Entertainment', 'Health', 'Education', 'Other']
        for cat in default_categories:
            try:
                self.cursor.execute('INSERT INTO categories (name) VALUES (?)', (cat,))
            except sqlite3.IntegrityError:
                pass
        
        self.conn.commit()
    
    def add_expense(self, date, category, description, amount):
        """Add new expense"""
        self.cursor.execute('''
            INSERT INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        ''', (date, category, description, amount))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_all_expenses(self):
        """Get all expenses"""
        self.cursor.execute('''
            SELECT id, date, category, description, amount 
            FROM expenses 
            ORDER BY date DESC, id DESC
        ''')
        return self.cursor.fetchall()
    
    def get_expenses_by_date_range(self, start_date, end_date):
        """Get expenses between dates"""
        self.cursor.execute('''
            SELECT id, date, category, description, amount 
            FROM expenses 
            WHERE date BETWEEN ? AND ?
            ORDER BY date DESC
        ''', (start_date, end_date))
        return self.cursor.fetchall()
    
    def get_expenses_by_category(self, category):
        """Get expenses by category"""
        self.cursor.execute('''
            SELECT id, date, category, description, amount 
            FROM expenses 
            WHERE category = ?
            ORDER BY date DESC
        ''', (category,))
        return self.cursor.fetchall()
    
    def get_total_expense(self):
        """Get total of all expenses"""
        self.cursor.execute('SELECT SUM(amount) FROM expenses')
        result = self.cursor.fetchone()[0]
        return result if result else 0
    
    def get_monthly_expense(self, year, month):
        """Get total expense for a month"""
        start_date = f"{year}-{month:02d}-01"
        if month == 12:
            end_date = f"{year + 1}-01-01"
        else:
            end_date = f"{year}-{month + 1:02d}-01"
        
        self.cursor.execute('''
            SELECT SUM(amount) FROM expenses 
            WHERE date >= ? AND date < ?
        ''', (start_date, end_date))
        result = self.cursor.fetchone()[0]
        return result if result else 0
    
    def get_category_totals(self):
        """Get total expense by category"""
        self.cursor.execute('''
            SELECT category, SUM(amount) as total 
            FROM expenses 
            GROUP BY category
            ORDER BY total DESC
        ''')
        return self.cursor.fetchall()
    
    def get_monthly_totals(self):
        """Get monthly expense totals"""
        self.cursor.execute('''
            SELECT strftime('%Y-%m', date) as month, SUM(amount) as total
            FROM expenses
            GROUP BY month
            ORDER BY month DESC
            LIMIT 12
        ''')
        return self.cursor.fetchall()
    
    def delete_expense(self, expense_id):
        """Delete an expense"""
        self.cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
        self.conn.commit()
    
    def update_expense(self, expense_id, date, category, description, amount):
        """Update an expense"""
        self.cursor.execute('''
            UPDATE expenses 
            SET date = ?, category = ?, description = ?, amount = ?
            WHERE id = ?
        ''', (date, category, description, amount, expense_id))
        self.conn.commit()
    
    def get_categories(self):
        """Get all categories"""
        self.cursor.execute('SELECT name FROM categories ORDER BY name')
        return [row[0] for row in self.cursor.fetchall()]
    
    def add_category(self, name):
        """Add new category"""
        try:
            self.cursor.execute('INSERT INTO categories (name) VALUES (?)', (name,))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def close(self):
        """Close database connection"""
        self.conn.close()