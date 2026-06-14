from playwright.async_api import async_playwright
import asyncio

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,  # 调试用False，服务器可改True
            slow_mo=30,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
                "--window-size=1920,1080",
                "--disable-dev-shm-usage",
                "--disable-extensions",
                "--start-maximized"
            ]
        )

        page = await browser.new_page(
            viewport={"width": 1920, "height": 1080},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
            locale="zh-CN",
            ignore_https_errors=True
        )

        # 关键：注入JS 清除webdriver自动化标记（核心反检测）
        await page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => false,
            });
            // 补充隐藏自动化相关属性
            delete navigator.__proto__.webdriver;
        """)

        # 访问页面
        await page.goto("https://www.baidu.com")
        print(await page.title())

        await browser.close()

asyncio.run(main())