
import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Load the local HTML file
        await page.goto(f"file://{os.path.abspath('test.html')}")

        # Wait for the pagination links to be visible
        await page.wait_for_selector('.pager-link', timeout=10000)

        # Take a screenshot of the initial state
        await page.screenshot(path='initial_page.png')

        # Click on the second page link
        await page.click('a.pager-link:has-text("2")')

        # Wait for the page to reload or content to change
        await page.wait_for_load_state('networkidle')

        # Verify that the URL has changed
        if "page=2" in page.url:
            print("Successfully navigated to page 2.")
        else:
            print("Failed to navigate to page 2.")

        # Take a screenshot of the second page
        await page.screenshot(path='second_page.png')

        await browser.close()

asyncio.run(main())
