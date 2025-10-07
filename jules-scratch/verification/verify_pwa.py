from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://localhost:3000")

    # Check for main components
    page.wait_for_selector(".title-bar")
    page.wait_for_selector(".entries-panel")
    page.wait_for_selector(".story-panel")

    page.screenshot(path="jules-scratch/verification/verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)