import sqlite3
import os

def init_db():
    # Ensure the db folder exists
    if not os.path.exists('db'):
        os.makedirs('db')
        
    # Connect to (or create) the database file
    con = sqlite3.connect("db/expenses.db")
    cur = con.cursor()
    
    # Create the transactions table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tx_date TEXT,
            description TEXT,
            amount REAL,
            category TEXT
        )
    """)
    
    con.commit()
    con.close()
    print("Database initialized successfully in db/expenses.db")

if __name__ == "__main__":
    init_db()