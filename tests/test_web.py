import pytest
from playwright.sync_api import Page, expect

def test_google_search(page: Page):
    # This test proves Playwright is working inside the container
    page.goto("https://www.google.com")
    expect(page).to_have_title("Google")
    print("\n[Container Log] Google title verified successfully!")