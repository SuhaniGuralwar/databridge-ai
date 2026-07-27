import sqlite3
import pandas as pd

def init_mock_db():
    conn = sqlite3.connect("enterprise_sales.db")
    cursor = conn.cursor()
    
    # Create Customers Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT,
            region TEXT,
            tier TEXT
        )
    ''')
    
    # Create Orders Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            amount REAL,
            order_date TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    ''')
    
    # Seed mock data if database is empty
    cursor.execute("SELECT COUNT(*) FROM customers")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("INSERT INTO customers VALUES (?, ?, ?, ?)", [
            (101, 'Acme Corp', 'North America', 'Enterprise'),
            (102, 'Global Tech', 'Europe', 'Mid-Market'),
            (103, 'Nexus Systems', 'Asia-Pacific', 'Enterprise'),
            (104, 'Urban Retail', 'North America', 'SMB')
        ])
        
        cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [
            (5001, 101, 12500.00, '2026-01-15'),
            (5002, 102, 4300.50, '2026-02-10'),
            (5003, 101, 8900.00, '2026-03-01'),
            (5004, 103, 21000.00, '2026-03-12'),
            (5005, 104, 1200.00, '2026-04-05')
        ])
    
    conn.commit()
    conn.close()

def run_query(query: str):
    conn = sqlite3.connect("enterprise_sales.db")
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df