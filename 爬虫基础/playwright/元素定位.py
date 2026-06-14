import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://www.baidu.com")

        # 1. 文本选择器（等价原 text=新闻）
        el = page.get_by_text("新闻")

        # 2. XPath 定位
        el = page.locator("//div")

        # 3. 获取元素列表 + 遍历取值
        items = page.locator(".list-item")
        # count() 获取元素总数，再按索引遍历
        count = await items.count()
        for i in range(count):
            item = items.nth(i)
            text = await item.inner_text()
            print(text)

        await browser.close()

asyncio.run(main())