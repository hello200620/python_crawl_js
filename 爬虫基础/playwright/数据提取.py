import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser=await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("https://www.baidu.com")

        #单元素提取
        #可见文字
        text=await page.inner_text('//body')
        #内部html
        html = await page.inner_html('//body')
        #属性
        links = page.locator('//*[@id="s-top-left"]/a')
        count = await links.count()
        for i in range(count):
            href = await links.nth(i).get_attribute('href')
            text= await links.nth(i).inner_text()

        #整页html
        html = await page.content()
        print(html)


asyncio.run(main())