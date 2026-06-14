import asyncio

from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser=await p.chromium.launch(headless=True)
        page=await browser.new_page()
        await page.goto("https://www.baidu.com")

        #页面截图
        await page.screenshot(path="screenshot.png")

        #元素截图
        el=page.locator('//*[@id="chat-textarea"]')
        await el.screenshot(path='element.png')

        #指定区域截图
        await page.screenshot(path='clip.png',clip={
            "x":0,"y":0,"width":640,"height":480
        })


asyncio.run(main())