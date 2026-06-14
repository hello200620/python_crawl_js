import asyncio
from playwright.async_api import async_playwright

async def crawl_urls(urls,concurrency=5):
    semaphore = asyncio.Semaphore(concurrency)
    results = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        async def fetch(url):
            async with semaphore:
                context = await browser.new_context()
                page = await context.new_page()
                try:
                    await page.goto(url,timeout=3000,wait_until="domcontentloaded")
                    title = await page.title()
                    print(f"{url}: {title}")
                    results.append(f"{url}: {title}")
                except Exception as e:
                    print(f"{url}: {e}")
                finally:
                    await context.close()

        await asyncio.gather(*[fetch(url) for url in urls])
        await browser.close()
    return results


urls = [
    'https://movie.douban.com/typerank?type_name=剧情&type=11&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=喜剧&type=24&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=动作&type=5&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=爱情&type=13&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=科幻&type=17&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=动画&type=25&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=悬疑&type=10&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=惊悚&type=19&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=恐怖&type=20&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=纪录片&type=1&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=短片&type=23&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=情色&type=6&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=音乐&type=14&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=歌舞&type=7&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=家庭&type=28&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=儿童&type=8&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=传记&type=2&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=历史&type=4&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=战争&type=22&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=犯罪&type=3&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=西部&type=27&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=奇幻&type=16&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=冒险&type=15&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=灾难&type=12&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=武侠&type=29&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=古装&type=30&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=运动&type=18&interval_id=100:90&action=',
    'https://movie.douban.com/typerank?type_name=黑色电影&type=31&interval_id=100:90&action='
]
data=asyncio.run(crawl_urls(urls,concurrency=5))
print(data)