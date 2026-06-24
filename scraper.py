import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def scrape_url(url: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        try:
            # Set a timeout for the page load
            await page.goto(url, wait_until="networkidle", timeout=60000)
            content = await page.content()
            
            # Use BeautifulSoup to clean the HTML
            soup = BeautifulSoup(content, "html.parser")
            
            # Remove unwanted tags
            for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
                tag.decompose()
            
            # Get the text but preserve some structure if possible
            # Or just return the cleaned HTML as a string
            # For AI, cleaned HTML might be better to see labels
            return str(soup.body if soup.body else soup)
            
        except Exception as e:
            return f"Error scraping {url}: {str(e)}"
        finally:
            await browser.close()

if __name__ == "__main__":
    # Test
    test_url = "https://www.geeksforgeeks.org/operating-systems-mcqs/"
    result = asyncio.run(scrape_url(test_url))
    print(result[:1000])
