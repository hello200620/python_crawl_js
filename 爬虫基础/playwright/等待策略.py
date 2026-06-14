from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        #默认等待到load事件
        page.goto("https://www.baidu.com")
        #只等DOM,不等图片,适合纯数据页面
        page.goto("https://www.baidu.com",wait_until='domcontentloaded')
        #等待网络完全空闲,适合数据通过js渲染用
        page.goto("https://www.baidu.com",wait_until='networkidle')

