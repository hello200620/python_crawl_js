import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://www.baidu.com")

        dic = await page.evaluate("""
          ()=> {
              return {
                title:document.title,
                 url:window.location.href
              }
          }""")
        print(dic)




asyncio.run(main())