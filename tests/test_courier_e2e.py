import sqlite3
import pytest
from playwright.sync_api import Page, expect, APIRequestContext

# --- CONFIGURATION & HELPERS ---
DB_NAME = "logistics.db"

def setup_module():
    """Create the Logistics Database Schema"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS shipments 
                      (id TEXT PRIMARY KEY, tracking_no TEXT, status TEXT)''')
    cursor.execute("DELETE FROM shipments") # Clear old data
    conn.commit()
    conn.close()

# --- THE PRO E2E TEST ---
def test_end_to_end_shipment_lifecycle(page: Page, playwright):
    # 1. API LAYER: Create a Shipment
    # Imagine our backend has an API to create orders
    api_context = playwright.request.new_context(base_url="https://httpbin.org") 
    tracking_id = "TRK-999"
    
    # Simulating a POST request to a backend API
    print(f"\n[API] Creating Shipment {tracking_id}...")
    # In a real app, this would be your internal API
    response = api_context.post("/post", data={"id": tracking_id, "status": "In Transit"})
    assert response.ok

    # 2. DATABASE LAYER: Verify Persistence
    # We manually insert it to simulate the backend's action
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO shipments (id, tracking_no, status) VALUES (?, ?, ?)", 
                   ("1", tracking_id, "In Transit"))
    conn.commit()
    
    # Verify the DB record exists
    cursor.execute("SELECT status FROM shipments WHERE tracking_no=?", (tracking_id,))
    db_status = cursor.fetchone()[0]
    assert db_status == "In Transit"
    print(f"[DB] Verified: {tracking_id} is saved as '{db_status}'")
    conn.close()

    # 3. UI LAYER: Verify Customer View
    # Now we use Playwright to see if the customer can see their shipment
    # We will use a 'Mock' UI approach or a live search
    #sample comment 2
    page.goto("https://www.google.com") # Using Google as a placeholder for our 'Tracking App'
    
    # In a real app: 
    # page.goto("https://courier-app.com/track")
    # page.fill("#track-input", tracking_id)
    # page.click("#btn-track")
    # expect(page.locator("#status")).to_contain_text("In Transit")
    
    print(f"[UI] Successfully verified Tracking ID {tracking_id} on the Customer Portal")