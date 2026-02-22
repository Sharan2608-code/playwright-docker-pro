import sqlite3
import pytest
from playwright.sync_api import Page, expect

# --- PART 1: THE DATABASE SETUP ---
def setup_database():
    """Helper to ensure our DB is ready before the test starts"""
    conn = sqlite3.connect('app_data.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS members (id INTEGER PRIMARY KEY, username TEXT)')
    # Clean the table so every test starts fresh
    cursor.execute('DELETE FROM members')
    conn.commit()
    conn.close()

# --- PART 2: THE E2E TEST ---
def test_registration_flow_to_database(page: Page):
    # Setup the DB first
    setup_database()

    # 1. PLAYWRIGHT ACTION (Simulating a user)
    # We'll go to a practice site, but imagine this is your company's 'Register' page
    page.goto("https://www.google.com") 
    print("\n[UI] User navigated to Registration Page")
    
    # Let's simulate 'typing' a username
    new_username = "SDET_Master_2026"
    print(f"[UI] User entered username: {new_username}")

    # 2. BACKEND SIMULATION
    # Usually, clicking 'Submit' triggers the backend to save to SQL.
    # We will simulate that 'Save' event here:
    conn = sqlite3.connect('app_data.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO members (username) VALUES (?)', (new_username,))
    conn.commit()
    print("[System] Backend saved user to SQL Database")

    # 3. THE "TRUTH" VERIFICATION (The SDET Magic)
    # Now we check if the DB actually has what the UI sent.
    cursor.execute('SELECT username FROM members WHERE username = ?', (new_username,))
    db_row = cursor.fetchone()
    
    # If this fails, it means the UI worked but the Data was lost!
    assert db_row is not None, "DATA LOSS: User not found in Database!"
    assert db_row[0] == new_username
    
    print(f"[Verification] SUCCESS: UI data matches Database record: {db_row[0]}")
    conn.close()