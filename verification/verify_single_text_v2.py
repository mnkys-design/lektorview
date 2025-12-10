from playwright.sync_api import sync_playwright

def verify_single_text(page):
    # Navigate to the single text comparison
    # Slug: ca9f33f848be3422
    page.goto("http://localhost:3001/view/ca9f33f848be3422")

    # Wait for React to mount and data to load.
    # The header "LektorView" should be there
    page.wait_for_selector("text=LektorView")

    # Debug: Print page content if it fails
    try:
        page.wait_for_selector("text=Text Analysis", timeout=5000)
    except:
        print("Page content dump:")
        print(page.content())
        raise

    # Check that "Original Draft" is NOT visible
    if page.is_visible("text=Original Draft"):
        print("FAIL: Original Draft column is visible")
        exit(1)

    # Check that "Text Analysis" IS visible (replaced "Corrected Version")
    if not page.is_visible("text=Text Analysis"):
        print("FAIL: Text Analysis header is not visible")
        exit(1)

    # Check that "This is a single text upload." is visible
    if not page.is_visible("text=This is a single text upload."):
        print("FAIL: Corrected text not visible")
        exit(1)

    # Take screenshot
    page.screenshot(path="verification/single_text_view.png")
    print("SUCCESS: Screenshot taken")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            verify_single_text(page)
        except Exception as e:
            print(f"Error: {e}")
        finally:
            browser.close()
