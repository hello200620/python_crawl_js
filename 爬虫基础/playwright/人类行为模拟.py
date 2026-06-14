import random
import asyncio
from playwright.async_api import async_playwright


# 基础延时
async def human_delay(min_s=0.2, max_s=0.8):
    """随机等待，默认 0.2~0.8秒"""
    await asyncio.sleep(random.uniform(min_s, max_s))

# 模拟真人逐字输入
async def human_type(page, selector, text, clear_input=True):
    """
    :param selector: 元素选择器
    :param text: 要输入的内容
    :param clear_input: 是否先清空输入框
    """
    el = page.locator(selector)
    await el.click()
    if clear_input:
        await el.fill("")
    for char in text:
        await el.type(char, delay=random.randint(50, 200))

# 模拟真人点击（带位置偏移+点击延时）
async def human_click(page, selector):
    """模拟自然点击，非精准中心点"""
    el = page.locator(selector)
    box = await el.bounding_box()
    if box:
        # 随机偏移，避免每次都点正中心
        x = box["x"] + random.uniform(5, box["width"] - 5)
        y = box["y"] + random.uniform(5, box["height"] - 5)
        await page.mouse.click(x, y, delay=random.randint(20, 80))
    else:
        # 元素无坐标时降级普通点击
        await el.click(delay=random.randint(20, 80))

# 页面滚动（模拟浏览）
async def human_scroll(page):
    """随机上下滚动一段距离"""
    distance = random.randint(200, 700)
    await page.evaluate(f"window.scrollBy(0, {distance})")
    await human_delay(0.4, 1.0)

# 鼠标悬停（适配下拉菜单/悬浮提示）
async def human_hover(page, selector):
    """鼠标悬浮在元素上"""
    el = page.locator(selector)
    await el.hover()
    await human_delay(0.3, 0.7)

# 输入后按回车提交
async def human_press_enter(page):
    """模拟按下回车键提交"""
    await page.keyboard.press("Enter", delay=random.randint(30, 100))
    await human_delay()

# 页面随机停留（模拟阅读）
async def human_stay(min_s=1.0, max_s=3.0):
    """页面停留，模拟真人阅读"""
    await asyncio.sleep(random.uniform(min_s, max_s))

#连续滚动页面
async def browse_demo(page, scroll_times=3):
    for _ in range(scroll_times):
        await human_scroll(page)
        await human_stay(0.8, 1.5)

async def search_demo(page):
    await human_stay()
    # 输入关键词
    await human_type(page, '//*[@id="chat-textarea"]', "js逆向教程")
    await human_delay()
    # 回车搜索
    await human_press_enter(page)
    await human_stay(10, 11)
    await browse_demo(page,5)




async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://www.baidu.com")

        # 执行流程
        await search_demo(page)

        await asyncio.sleep(3)
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())