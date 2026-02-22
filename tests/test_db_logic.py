import sqlite3
import pytest

def test_user_table_setup():
    # 1. THE CONNECTION
    # This creates 'pro_database.db' in your folder if it doesn't exist.
    connection = sqlite3.connect('pro_database.db')
    
    # 2. THE CURSOR
    # Think of the cursor as your "Blinking Pointer" or "Robot Hand" 
    # that actually types the SQL commands for you.
    cursor = connection.cursor()

    # 3. CREATE THE TABLE
    # We use "IF NOT EXISTS" so it doesn't crash if you run the test twice.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE
        )
    ''')

    # 4. INSERT DATA
    # We add a test user to the table.
    cursor.execute('INSERT INTO users (name, email) VALUES (?, ?)', 
                   ("Tester", "test@example.com"))
    
    # 5. THE COMMIT (Crucial!)
    # Database changes are "drafts" until you commit them. 
    # This is like hitting 'Save' on a document.
    connection.commit()

    # 6. VERIFY (The QA Part)
    # We ask the database: "Give me the user named Tester"
    cursor.execute('SELECT name FROM users WHERE name="Tester"')
    result = cursor.fetchone() # Get the first match

    # If result[0] is "Tester", the test passes!
    assert result[0] == "Tester"
    print(f"\n[Database] Success! Found user: {result[0]}")

    # 7. CLEAN UP
    connection.close()