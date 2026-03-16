import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
from database import Database
from charts import ChartWindow
from export import ExportManager


class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Expense Tracker")
        self.root.geometry("950x650")
        self.root.configure(bg='#f5f5f5')
        
        # Database
        self.db = Database()
        self.export_manager = ExportManager(self.db)
        
        # Styles
        self.setup_styles()
        
        # Create UI
        self.create_widgets()
        
        # Load data
        self.load_expenses()
        self.update_summary()
    
    def setup_styles(self):
        """Setup ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Title.TLabel', font=('Arial', 20, 'bold'), background='#f5f5f5')
        style.configure('Header.TLabel', font=('Arial', 11, 'bold'), background='#f5f5f5')
        style.configure('Summary.TLabel', font=('Arial', 12), background='#e8f4f8')
        style.configure('TButton', font=('Arial', 10), padding=5)
        style.configure('Add.TButton', font=('Arial', 11, 'bold'))
        style.configure('Treeview', font=('Arial', 10), rowheight=28)
        style.configure('Treeview.Heading', font=('Arial', 10, 'bold'))
    
    def create_widgets(self):
        """Create all UI widgets"""
        
        # ===== Title =====
        title_frame = tk.Frame(self.root, bg='#3498db', pady=15)
        title_frame.pack(fill='x')
        
        title_label = tk.Label(
            title_frame, 
            text="💰 Expense Tracker", 
            font=('Arial', 22, 'bold'),
            bg='#3498db',
            fg='white'
        )
        title_label.pack()
        
        # ===== Input Frame =====
        input_frame = tk.LabelFrame(self.root, text="Add New Expense", font=('Arial', 11, 'bold'), bg='#f5f5f5', padx=15, pady=15)
        input_frame.pack(fill='x', padx=20, pady=15)
        
        # Date
        tk.Label(input_frame, text="Date:", font=('Arial', 10), bg='#f5f5f5').grid(row=0, column=0, sticky='w', pady=5)
        self.date_entry = ttk.Entry(input_frame, width=15, font=('Arial', 10))
        self.date_entry.insert(0, date.today().strftime('%Y-%m-%d'))
        self.date_entry.grid(row=0, column=1, padx=10, pady=5)
        
        # Category
        tk.Label(input_frame, text="Category:", font=('Arial', 10), bg='#f5f5f5').grid(row=0, column=2, sticky='w', pady=5)
        self.category_combo = ttk.Combobox(input_frame, width=15, font=('Arial', 10), state='readonly')
        self.category_combo['values'] = self.db.get_categories()
        self.category_combo.current(0)
        self.category_combo.grid(row=0, column=3, padx=10, pady=5)
        
        # Amount
        tk.Label(input_frame, text="Amount (₹):", font=('Arial', 10), bg='#f5f5f5').grid(row=0, column=4, sticky='w', pady=5)
        self.amount_entry = ttk.Entry(input_frame, width=12, font=('Arial', 10))
        self.amount_entry.grid(row=0, column=5, padx=10, pady=5)
        
        # Description
        tk.Label(input_frame, text="Description:", font=('Arial', 10), bg='#f5f5f5').grid(row=1, column=0, sticky='w', pady=5)
        self.desc_entry = ttk.Entry(input_frame, width=50, font=('Arial', 10))
        self.desc_entry.grid(row=1, column=1, columnspan=4, sticky='w', padx=10, pady=5)
        
        # Add Button
        add_btn = tk.Button(
            input_frame, 
            text="➕ Add Expense", 
            font=('Arial', 11, 'bold'),
            bg='#27ae60',
            fg='white',
            padx=15,
            pady=5,
            cursor='hand2',
            command=self.add_expense
        )
        add_btn.grid(row=1, column=5, padx=10, pady=5)
        
        # ===== Summary Frame =====
        summary_frame = tk.Frame(self.root, bg='#e8f4f8', pady=10)
        summary_frame.pack(fill='x', padx=20)
        
        self.total_label = tk.Label(
            summary_frame, 
            text="Total: ₹0.00", 
            font=('Arial', 13, 'bold'),
            bg='#e8f4f8',
            fg='#2c3e50'
        )
        self.total_label.pack(side='left', padx=20)
        
        self.monthly_label = tk.Label(
            summary_frame, 
            text="This Month: ₹0.00", 
            font=('Arial', 13, 'bold'),
            bg='#e8f4f8',
            fg='#2980b9'
        )
        self.monthly_label.pack(side='left', padx=20)
        
        self.count_label = tk.Label(
            summary_frame, 
            text="Transactions: 0", 
            font=('Arial', 12),
            bg='#e8f4f8',
            fg='#7f8c8d'
        )
        self.count_label.pack(side='right', padx=20)
        
        # ===== Treeview Frame =====
        tree_frame = tk.Frame(self.root, bg='#f5f5f5')
        tree_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side='right', fill='y')
        
        # Treeview
        columns = ('ID', 'Date', 'Category', 'Description', 'Amount')
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', yscrollcommand=scrollbar.set)
        
        # Column headings
        self.tree.heading('ID', text='ID')
        self.tree.heading('Date', text='Date')
        self.tree.heading('Category', text='Category')
        self.tree.heading('Description', text='Description')
        self.tree.heading('Amount', text='Amount (₹)')
        
        # Column widths
        self.tree.column('ID', width=50, anchor='center')
        self.tree.column('Date', width=100, anchor='center')
        self.tree.column('Category', width=120, anchor='center')
        self.tree.column('Description', width=350, anchor='w')
        self.tree.column('Amount', width=120, anchor='e')
        
        self.tree.pack(fill='both', expand=True)
        scrollbar.config(command=self.tree.yview)
        
        # Row colors
        self.tree.tag_configure('oddrow', background='#f9f9f9')
        self.tree.tag_configure('evenrow', background='#ffffff')
        
        # ===== Button Frame =====
        btn_frame = tk.Frame(self.root, bg='#f5f5f5', pady=10)
        btn_frame.pack(fill='x', padx=20)
        
        # View Chart Button
        chart_btn = tk.Button(
            btn_frame,
            text="📊 View Charts",
            font=('Arial', 10, 'bold'),
            bg='#9b59b6',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            command=self.show_charts
        )
        chart_btn.pack(side='left', padx=5)
        
        # Export Excel Button
        excel_btn = tk.Button(
            btn_frame,
            text="📥 Export Excel",
            font=('Arial', 10, 'bold'),
            bg='#1abc9c',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            command=self.export_excel
        )
        excel_btn.pack(side='left', padx=5)
        
        # Export CSV Button
        csv_btn = tk.Button(
            btn_frame,
            text="📄 Export CSV",
            font=('Arial', 10, 'bold'),
            bg='#3498db',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            command=self.export_csv
        )
        csv_btn.pack(side='left', padx=5)
        
        # Delete Button
        delete_btn = tk.Button(
            btn_frame,
            text="🗑️ Delete Selected",
            font=('Arial', 10, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            command=self.delete_expense
        )
        delete_btn.pack(side='right', padx=5)
        
        # Clear All Button
        clear_btn = tk.Button(
            btn_frame,
            text="🔄 Refresh",
            font=('Arial', 10),
            bg='#95a5a6',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            command=self.load_expenses
        )
        clear_btn.pack(side='right', padx=5)
    
    def add_expense(self):
        """Add new expense to database"""
        date_val = self.date_entry.get().strip()
        category = self.category_combo.get()
        description = self.desc_entry.get().strip()
        amount = self.amount_entry.get().strip()
        
        # Validation
        if not date_val:
            messagebox.showerror("Error", "Please enter a date!")
            return
        
        if not category:
            messagebox.showerror("Error", "Please select a category!")
            return
        
        if not amount:
            messagebox.showerror("Error", "Please enter an amount!")
            return
        
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount!")
            return
        
        # Validate date format
        try:
            datetime.strptime(date_val, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD")
            return
        
        # Add to database
        self.db.add_expense(date_val, category, description, amount)
        
        # Clear inputs
        self.desc_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        
        # Refresh
        self.load_expenses()
        self.update_summary()
        
        messagebox.showinfo("Success", f"Expense added: ₹{amount:,.2f}")
    
    def load_expenses(self):
        """Load all expenses into treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get expenses
        expenses = self.db.get_all_expenses()
        
        # Insert into treeview
        for i, expense in enumerate(expenses):
            tag = 'evenrow' if i % 2 == 0 else 'oddrow'
            formatted_amount = f"₹{expense[4]:,.2f}"
            self.tree.insert('', 'end', values=(expense[0], expense[1], expense[2], expense[3], formatted_amount), tags=(tag,))
    
    def update_summary(self):
        """Update summary labels"""
        total = self.db.get_total_expense()
        
        today = date.today()
        monthly = self.db.get_monthly_expense(today.year, today.month)
        
        expenses = self.db.get_all_expenses()
        count = len(expenses)
        
        self.total_label.config(text=f"Total: ₹{total:,.2f}")
        self.monthly_label.config(text=f"This Month: ₹{monthly:,.2f}")
        self.count_label.config(text=f"Transactions: {count}")
    
    def delete_expense(self):
        """Delete selected expense"""
        selected = self.tree.selection()
        
        if not selected:
            messagebox.showwarning("Warning", "Please select an expense to delete!")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete selected expense(s)?")
        
        if confirm:
            for item in selected:
                values = self.tree.item(item)['values']
                expense_id = values[0]
                self.db.delete_expense(expense_id)
            
            self.load_expenses()
            self.update_summary()
            messagebox.showinfo("Success", "Expense(s) deleted!")
    
    def show_charts(self):
        """Show charts window"""
        ChartWindow(self.root, self.db)
    
    def export_excel(self):
        """Export to Excel"""
        self.export_manager.export_to_excel()
    
    def export_csv(self):
        """Export to CSV"""
        self.export_manager.export_to_csv()
    
    def on_closing(self):
        """Handle window close"""
        self.db.close()
        self.root.destroy()


# ===== Main =====
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()