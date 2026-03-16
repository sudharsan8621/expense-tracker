# 💰 Expense Tracker

A desktop application built with Python and Tkinter to track daily expenses, visualize spending patterns, and export reports.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-green.svg)
![SQLite](https://img.shields.io/badge/SQLite-Database-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---


---

## ✨ Features

### Core Features:
- ➕ Add daily expenses with category
- 📋 View all expenses in table format
- 🗑️ Delete expenses
- 🔍 Auto-categorization

### Analytics:
- 📊 Pie chart - Category wise expenses
- 📈 Bar chart - Monthly spending trend
- 💰 Total expense summary
- 📅 Monthly expense tracking

### Export Options:
- 📥 Export to Excel (.xlsx)
- 📄 Export to CSV (.csv)
- 📊 Category summary report
- 📅 Monthly summary report

### Categories:
- 🍔 Food
- 🚌 Transport
- 🛒 Shopping
- 💡 Bills
- 🎬 Entertainment
- 🏥 Health
- 📚 Education
- 📦 Other

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.8+ | Programming Language |
| Tkinter | GUI Framework |
| SQLite | Database |
| Matplotlib | Charts & Graphs |
| Pandas | Data Processing |
| OpenPyXL | Excel Export |

---

## 📁 Project Structure
expense_tracker/
│
├── main.py # Main application & GUI
├── database.py # Database operations
├── charts.py # Chart generation
├── export.py # Excel/CSV export
├── expenses.db # SQLite database (auto-created)
├── requirements.txt # Dependencies
└── README.md # Documentation


---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker


Step 2: Create virtual environment

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate


Step 3: Install dependencies
pip install -r requirements.txt

Step 4: Run the application
python main.py


 Usage
Adding an Expense:
Enter the Date (format: YYYY-MM-DD)
Select a Category from dropdown
Enter the Amount in rupees
Add a Description (optional)
Click "Add Expense" button

Viewing Charts:
Click "📊 View Charts" button
Switch between tabs:
By Category - Pie chart
Monthly Trend - Bar chart


Exporting Data:
Click "📥 Export Excel" for Excel file
Click "📄 Export CSV" for CSV file
Choose save location
File includes:
All expenses
Category summary
Monthly summary

Deleting Expenses:
Select expense(s) in the table
Click "🗑️ Delete Selected"
Confirm deletion

📊 Database Schema
Expenses Table


Database Schema
Expenses Table

CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    amount REAL NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

Categories Table
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL
);


Sample Data
Date	Category	Description	Amount
2024-01-15	Food	Lunch at restaurant	₹500
2024-01-15	Transport	Bus ticket	₹50
2024-01-14	Shopping	Groceries	₹1,200
2024-01-14	Bills	Electricity bill	₹800
2024-01-13	Entertainment	Movie tickets	₹400


Troubleshooting
Common Issues:
1. Tkinter not found

# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# Mac
brew install python-tk


2. Matplotlib display error
# Install required backend
pip install PyQt5


3. Database error
Solution: Delete expenses.db file and restart application

4. Export not working
# Install openpyxl
pip install openpyxl pandas