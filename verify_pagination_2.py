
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

        # Get the total number of pages
        pages = await page.query_selector_all('.pager-link')
        print(f'Total pages found: {len(pages)}')

        # Click on the second page
        await page.click('.pager-link:nth-of-type(2)')

        # Wait for the content to update (you might need a more specific selector)
        await page.wait_for_load_state('networkidle')

        # Take a screenshot
        await page.screenshot(path='pagination_test.png')

        await browser.close()

asyncio.run(main())
