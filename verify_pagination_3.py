
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        with open('theme.xml', 'r') as f:
            content = f.read()

        await page.set_content(content)

        # Wait for the pagination links to be visible
        await page.wait_for_selector('.pager-link', timeout=10000)

        # Take a screenshot before clicking
        await page.screenshot(path='before_click.png')

        # Get the total number of pages
        pages = await page.query_selector_all('.pager-link')
        print(f'Total pages found: {len(pages)}')

        if len(pages) > 1:
            print("Attempting to click the second page link.")
            # Try to click the second page link
            try:
                second_page_link = page.locator('.pager-link').nth(1)
                await second_page_link.click(timeout=10000)

                # Wait for the content to update
                await page.wait_for_load_state('networkidle')

                # Take a screenshot
                await page.screenshot(path='pagination_test.png')
                print("Successfully clicked and took screenshot.")
            except Exception as e:
                print(f"An error occurred while clicking: {e}")
                await page.screenshot(path='click_error.png')
        else:
            print("Not enough page links to test pagination.")

        await browser.close()

asyncio.run(main())
