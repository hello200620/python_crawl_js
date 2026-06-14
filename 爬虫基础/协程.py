import asyncio
import aiohttp
import aiofiles

url_list = [f"https://httpbin.org/get?id={i}" for i in range(20)]


async def save_to_file(file_name, html):
    async with aiofiles.open(f"{file_name}.txt", "w", encoding="utf-8") as f:
        await f.write(html)


async def crawl_and_save(url, session):
    try:
        # 超时改成5秒
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
            html = await resp.text()
            raw_name = url.split("/")[-1]
            file_name = raw_name.replace("?", "")
            await save_to_file(file_name, html)
            print(f"已保存：{file_name}.txt")
    except Exception as e:
        # 捕获超时/网络错误，跳过失败链接，不崩程序
        print(f"【失败】{url} 异常：{str(e)}")


async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [crawl_and_save(url, session) for url in url_list]
        await asyncio.gather(*tasks)
    print("\n全部任务执行结束！")


if __name__ == '__main__':
    asyncio.run(main())