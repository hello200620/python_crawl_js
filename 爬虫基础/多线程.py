import requests
from concurrent.futures import ThreadPoolExecutor,as_completed
from threading import Lock
#多线程同时写入同一个列表 / 文件，需要threading.Lock()
lock=Lock()

#总数据
data_list=[]

def crawler(url):
    try:
        resp=requests.get(url)
        resp.raise_for_status()
        html=resp.text[:20]
        with lock:
            data_list.append(html)
        return f"{url}:{html}"
    except Exception as e:
        print(f"{url}:{e}")
        return f"{url}:{e}"


if __name__=='__main__':
    urls = [
        "https://www.baidu.com",
        "https://httpbin.org",
        "https://www.bilibili.com",
        "https://www.qq.com",
        "https://www.163.com",
        "https://www.sina.com.cn",
        "https://www.ifeng.com",
        "https://www.zhihu.com",
        "https://www.csdn.net",
        "https://www.github.com",
        "https://gitee.com",
        "https://www.taobao.com",
        "https://www.jd.com",
        "https://www.douban.com",
        "https://www.youku.com",
        "https://www.iqiyi.com",
        "https://www.sohu.com",
        "https://www.36kr.com",
        "https://www.51cto.com",
        "https://www.imooc.com"
    ]
    #多线程池
    with ThreadPoolExecutor(max_workers=10) as pool:
        tasks=[pool.submit(crawler,url) for url in urls]
        #谁先执行完谁先迭代，返回顺序≠urls 列表顺序
        for task in as_completed(tasks):
            print(task.result())

    print(f"所有数据:{data_list}")




