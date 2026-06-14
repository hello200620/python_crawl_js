import asyncio
from playwright.async_api import async_playwright
import json

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto("https://www.baidu.com")

        #先登录,再保存cookie信息
        await context.storage_state(path='auth.json')
        #以后每次启动都恢复
        context = await browser.new_context(storage_state='auth.json')
        page = await context.new_page()
        await page.goto("https://www.baidu.com")

        #手动保存cookie
        cookies=await context.cookies()
        with open('cookies.json', 'w') as f:
            json.dump(cookies, f)
        #下次直接恢复
        with open('cookies.json', 'r') as f:
            cookies = json.load(f)
        await context.add_cookies(cookies)




asyncio.run(main())