import asyncio
from playwright.async_api import async_playwright

api_resp=[]

async def capture_api(response):
    if response.status != 200:
        return
    resp_url=response.url
    skip_urls=(".png", ".jpg", ".gif", ".css", ".js", ".ico")
    if resp_url.endswith(skip_urls):
        return
    try:
        json_data=await response.json()
        print(f"捕获接口:{resp_url}")
        print(f"捕获数据:{json_data}",'\n')
    except Exception as e:
        print(f"{resp_url}:{e}")
        return




async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        page.on('response', capture_api)
        await page.goto("https://movie.douban.com/typerank?type_name=%E5%96%9C%E5%89%A7&type=24&interval_id=100:90&action=")
        await page.wait_for_load_state('networkidle')
        print(api_resp)

asyncio.run(main())