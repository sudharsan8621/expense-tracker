import pandas as pd
from tkinter import filedialog, messagebox
from datetime import datetime


class ExportManager:
    def __init__(self, database):
        self.db = database
    
    def export_to_excel(self):
        """Export all expenses to Excel file"""
        try:
            # Get all expenses
            expenses = self.db.get_all_expenses()
            
            if not expenses:
                messagebox.showwarning("Warning", "No expenses to export!")
                return False
            
            # Create DataFrame
            df = pd.DataFrame(expenses, columns=['ID', 'Date', 'Category', 'Description', 'Amount'])
            
            # Remove ID column for export
            df = df.drop('ID', axis=1)
            
            # Add summary
            total = df['Amount'].sum()
            
            # Ask for save location
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialfilename=f"expenses_{datetime.now().strftime('%Y%m%d')}.xlsx"
            )
            
            if not filename:
                return False
            
            # Create Excel writer
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # Main expenses sheet
                df.to_excel(writer, sheet_name='Expenses', index=False)
                
                # Category summary sheet
                category_summary = df.groupby('Category')['Amount'].agg(['sum', 'count', 'mean'])
                category_summary.columns = ['Total', 'Count', 'Average']
                category_summary = category_summary.round(2)
                category_summary.to_excel(writer, sheet_name='Category Summary')
                
                # Monthly summary sheet
                df['Month'] = pd.to_datetime(df['Date']).dt.to_period('M')
                monthly_summary = df.groupby('Month')['Amount'].agg(['sum', 'count'])
                monthly_summary.columns = ['Total', 'Transactions']
                monthly_summary.to_excel(writer, sheet_name='Monthly Summary')
            
            messagebox.showinfo("Success", f"Exported successfully!\n\nFile: {filename}\nTotal Records: {len(expenses)}\nTotal Amount: ₹{total:,.2f}")
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Export failed!\n\n{str(e)}")
            return False
    
    def export_to_csv(self):
        """Export all expenses to CSV file"""
        try:
            expenses = self.db.get_all_expenses()
            
            if not expenses:
                messagebox.showwarning("Warning", "No expenses to export!")
                return False
            
            df = pd.DataFrame(expenses, columns=['ID', 'Date', 'Category', 'Description', 'Amount'])
            df = df.drop('ID', axis=1)
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialfilename=f"expenses_{datetime.now().strftime('%Y%m%d')}.csv"
            )
            
            if not filename:
                return False
            
            df.to_csv(filename, index=False)
            
            messagebox.showinfo("Success", f"Exported to CSV successfully!\n\nFile: {filename}")
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Export failed!\n\n{str(e)}")
            return False