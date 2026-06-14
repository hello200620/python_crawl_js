import json
import time
import requests
import execjs
import threading  # 仅新增该导入
from openpyxl import Workbook
from concurrent.futures import ThreadPoolExecutor, as_completed

# ===================== 代理配置 =====================
API_URL = "https://dps.kdlapi.com/api/getdps/?secret_id=o0mlgoxxlbf0dpwkyznn&signature=5hgygwe1yhu5yh1ky5toe6pwpmu4ivrb&num=1&sep=1"
PROXY_USER = "d4635388144"
PROXY_PWD = "9kwunw9t"
# 全局代理变量（多线程共享）
proxies = None
# 最大重试次数（单页请求失败换新IP重试）
MAX_RETRY = 2
# 新增：代理线程锁，防止多线程同时获取IP
proxy_lock = threading.Lock()


# 获取新代理IP并更新全局 proxies
def get_new_proxy():
    global proxies
    # 加锁：同一时间只允许一个线程获取代理
    with proxy_lock:
        try:
            resp = requests.get(API_URL, timeout=8)
            proxy_ip = resp.text.strip()
            if not proxy_ip or ":" not in proxy_ip:
                print("代理IP获取无效，等待重试...")
                return False

            proxies = {
                "http": f"http://{PROXY_USER}:{PROXY_PWD}@{proxy_ip}/",
                "https": f"http://{PROXY_USER}:{PROXY_PWD}@{proxy_ip}/"
            }
            print(f"成功获取新代理: {proxy_ip}")
            return True
        except Exception as e:
            print(f"获取代理IP失败: {str(e)}")
            return False


# 程序启动先初始化一次代理
get_new_proxy()

# ===================== Excel 初始化 =====================
wb = Workbook()
ws = wb.active
ws.append(["商品id", "商品图片描述", '价格', '商品详情', '售后服务'])

# ===================== Cookie & JS 加载 =====================
cookies = {
    'SERVERID': '215',
    'home_page_yxb': '%7B%22gameid%22%3A%22G10%22%2C%22gamename%22%3A%22%E5%9C%B0%E4%B8%8B%E5%9F%8E%E4%B8%8E%E5%8B%87%E5%A3%AB%22%2C%22groupid%22%3A%22G10P001%22%2C%22serverid%22%3A%22G10P001001%22%2C%22groupserver%22%3A%22%E5%B9%BF%E4%B8%9C%E5%8C%BA%2F%E5%B9%BF%E4%B8%9C1%E5%8C%BA%22%2C%22tradeplace%22%3A%22%22%2C%22tradeplacename%22%3A%22%E4%BA%A4%E6%98%93%E6%96%B9%E5%BC%8F%22%2C%22camp%22%3A%22%22%2C%22refresh%22%3A%221%22%7D',
    'utp_201612612918618': '100.101',
    'Hm_lvt_6fb35abaf76325a4316e33e23c984e73': '1780197764,1780230099',
    'HMACCOUNT': 'A36F121ED9F10777',
    'home_page_search': '%7B%22gameid%22%3A%22A5776%22%2C%22goodschannel%22%3A%22100003%22%2C%22camp%22%3Anull%7D',
    'Hm_lpvt_6fb35abaf76325a4316e33e23c984e73': '1780233213',
}

with open('lb-sign加密.js', 'r', encoding='utf-8') as f:
    ctx = execjs.compile(f.read())


# ===================== 数据处理函数 =====================
def dict_to_string(detail):
    res = []
    for v in detail.values():
        if isinstance(v, list):
            for item in v:
                res.append(item["serviceName"])
                res.append(item["serviceDescription"])
        elif v is not None and v is not False:
            res.append(str(v))
    return "||".join(res)


# ===================== 单页爬取（带IP轮换+重试） =====================
def crawl_page(page):
    retry_count = 0
    while retry_count < MAX_RETRY:
        try:
            data = {
                "marketRequestSource": "search",
                "sellerType": "C",
                "gameId": "A5517",
                "gtid": "100003",
                "tradePlace": "0",
                "goodsSortType": "1",
                "extendAttrList": [],
                "pageNum": 1,
                "pageSize": 30
            }
            js_resp = ctx.call("aef", data)
            timestamp = js_resp['lb-timestamp']
            sign = js_resp['lb-sign']

            headers = {
                'Accept': 'application/json, text/javascript, */*; q=0.01',
                'Accept-Language': 'zh-CN,zh;q=0.9',
                'Connection': 'keep-alive',
                'Content-Type': 'application/json',
                'Origin': 'https://search.7881.com',
                'Referer': 'https://search.7881.com/',
                'Sec-Fetch-Dest': 'empty',
                'Sec-Fetch-Mode': 'cors',
                'Sec-Fetch-Site': 'same-site',
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
                'lb-sign': sign,
                'lb-timestamp': str(timestamp),
                'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
            }

            json_data = json.dumps(data, separators=(',', ':'))
            url = 'https://gw.7881.com/goods-service-api/api/goods/list'

            # 使用当前全局代理请求
            resp = requests.post(
                url,
                cookies=cookies,
                headers=headers,
                data=json_data,
                proxies=proxies,
                timeout=4
            )
            # 状态码非200 判定为封禁/异常
            resp.raise_for_status()
            lists = resp.json()['body']['results']

            page_data = []
            for item in lists:
                goodsId = item['goodsId']
                info_img_url = item['defaultImg']
                price = item['originPriceStr']
                info = item['title']
                detail = item['goodsFlagDictionaryDTO']
                sold_service = dict_to_string(detail)
                page_data.append([goodsId, info_img_url, price, info, sold_service])

            print(f"第{page}页爬取成功")
            return page_data

        except requests.exceptions.HTTPError:
            # 403/429 等 = IP被封，换新代理
            retry_count += 1
            print(f"第{page}页 IP封禁/访问受限，准备更换代理，第{retry_count}次重试")
            get_new_proxy()
            time.sleep(1)

        except Exception as e:
            # 网络超时、代理失效等其他错误
            retry_count += 1
            print(f"第{page}页 请求异常: {str(e)}，第{retry_count}次重试")
            get_new_proxy()
            time.sleep(1)

    # 超过最大重试仍失败
    print(f"第{page}页 重试{MAX_RETRY}次全部失败，跳过该页")
    return []


# ===================== 线程池主逻辑 =====================
if __name__ == '__main__':
    page_list = list(range(1, 100))
    max_workers = 6  # 线程数适当调低，降低代理压力

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_map = {executor.submit(crawl_page, page): page for page in page_list}
        for future in as_completed(future_map):
            data_rows = future.result()
            for row in data_rows:
                ws.append(row)

    wb.save('部落冲突.xlsx')
    print("全部任务执行完毕，文件已保存!!!")