from playwright.async_api import async_playwright
import asyncio

async def main():
    async with async_playwright() as p:
        browser=await p.chromium.launch(headless=False)
        page=await browser.new_page()
        await page.goto("https://www.baidu.com/s?ie=utf-8&f=8&rsv_bp=1&rsv_idx=1&tn=baidu&wd=%E6%9D%8E%E7%99%BD&fenlei=256&rsv_pq=0x9583d6e904409cd2&rsv_t=8967YezVu7ico5YICiDwlPCLyOdDobNPQg6euC9rMF4xtDRMNTmEwC8vtNuM&rqlang=en&rsv_enter=1&rsv_dl=tb_enter&rsv_sug3=9&rsv_sug1=10&rsv_sug7=101&rsv_btype=i&inputT=189775&rsv_sug4=192650")

        #输入
        #先清空再填
        await page.fill('//*[@id="chat-textarea"]','李白')
        #逐字填写,模拟人类
        await page.type('//*[@id="chat-textarea"]','白居易111')

        #拖拽
        await page.drag_and_drop('','')

        #滚动
        #滚到底部
        await page.evaluate("window.scrollTo(0,document.body.scrollHeight)")
        #滚到元素处
        await page.locator('//*[@id="rs_new"]/div/div').scroll_into_view_if_needed()

        #点击
        await page.click('//*[@id="9"]/div/div/div/div[1]/div/h3/a/div/div/p/span/span/span')
        await page.locator('//*[@id="9"]/div/div/div/div[1]/div/h3/a/div/div/p/span/span/span').click()








        input()

asyncio.run(main())