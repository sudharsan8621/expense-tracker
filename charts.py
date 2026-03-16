import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk


class ChartWindow:
    def __init__(self, parent, database):
        self.db = database
        self.window = tk.Toplevel(parent)
        self.window.title("📊 Expense Charts")
        self.window.geometry("900x600")
        self.window.configure(bg='#f0f0f0')
        
        self.create_widgets()
    
    def create_widgets(self):
        # Tab control
        self.tab_control = ttk.Notebook(self.window)
        
        # Tab 1: Category Pie Chart
        self.tab1 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab1, text='📊 By Category')
        self.create_category_chart()
        
        # Tab 2: Monthly Bar Chart
        self.tab2 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab2, text='📈 Monthly Trend')
        self.create_monthly_chart()
        
        self.tab_control.pack(expand=1, fill='both', padx=10, pady=10)
    
    def create_category_chart(self):
        """Create pie chart for category-wise expenses"""
        data = self.db.get_category_totals()
        
        if not data:
            label = tk.Label(self.tab1, text="No data available", font=('Arial', 14))
            label.pack(pady=50)
            return
        
        categories = [row[0] for row in data]
        amounts = [row[1] for row in data]
        
        # Create figure
        fig, ax = plt.subplots(figsize=(8, 5))
        
        # Colors
        colors = ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF', '#FF9F40', '#C9CBCF', '#7BC225']
        
        # Pie chart
        wedges, texts, autotexts = ax.pie(
            amounts, 
            labels=categories, 
            autopct='%1.1f%%',
            colors=colors[:len(categories)],
            startangle=90,
            explode=[0.02] * len(categories)
        )
        
        ax.set_title('Expenses by Category', fontsize=14, fontweight='bold')
        
        # Add legend
        total = sum(amounts)
        legend_labels = [f'{cat}: ₹{amt:,.0f}' for cat, amt in zip(categories, amounts)]
        ax.legend(wedges, legend_labels, title="Categories", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))
        
        plt.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.tab1)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def create_monthly_chart(self):
        """Create bar chart for monthly expenses"""
        data = self.db.get_monthly_totals()
        
        if not data:
            label = tk.Label(self.tab2, text="No data available", font=('Arial', 14))
            label.pack(pady=50)
            return
        
        # Reverse to show chronological order
        data = list(reversed(data))
        months = [row[0] for row in data]
        amounts = [row[1] for row in data]
        
        # Create figure
        fig, ax = plt.subplots(figsize=(8, 5))
        
        # Bar chart
        bars = ax.bar(months, amounts, color='#36A2EB', edgecolor='#2980B9', linewidth=1.5)
        
        # Add value labels on bars
        for bar, amount in zip(bars, amounts):
            height = bar.get_height()
            ax.annotate(f'₹{amount:,.0f}',
                       xy=(bar.get_x() + bar.get_width() / 2, height),
                       xytext=(0, 3),
                       textcoords="offset points",
                       ha='center', va='bottom', fontsize=9)
        
        ax.set_xlabel('Month', fontsize=11)
        ax.set_ylabel('Amount (₹)', fontsize=11)
        ax.set_title('Monthly Expenses', fontsize=14, fontweight='bold')
        
        # Rotate x-axis labels
        plt.xticks(rotation=45, ha='right')
        
        # Grid
        ax.yaxis.grid(True, linestyle='--', alpha=0.7)
        ax.set_axisbelow(True)
        
        plt.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.tab2)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)