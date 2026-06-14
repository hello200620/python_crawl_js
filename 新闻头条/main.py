import execjs
import requests
from urllib.parse import urlencode

cookies = {
    'tt_webid': '7615462379279468059',
    'gfkadpd': '24,6457',
    'ttcid': 'dced34778b014bf08c0d443cca4dc05337',
    'local_city_cache': '%E5%AE%A3%E5%9F%8E',
    '_ga': 'GA1.1.900364780.1780476009',
    'csrftoken': 'a7c6ecb71e5a7f02a3e821051e0a4ad5',
    's_v_web_id': 'verify_mpxtg0xy_eLSwA5xq_kx6W_40YZ_By01_01dkqEurjOGQ',
    'ttwid': '1%7CKtCpKwebI5vBzhw9cw2LHedPs48Al74pO7_7wXGSXQo%7C1780487006%7Cf23e60de5db11bd5f9f4aedcf54f13ca817bf71de26e0a705d8e2544e37e44b6',
    '_ga_QEHZPBE5HH': 'GS2.1.s1780487007$o3$g0$t1780487007$j60$l0$h0',
    'tt_scid': 'KuWUNAdCTSDF-NIfozHleg4uql8uETpOr6m8G7ZQAgbnH88N0GEUeb6iH.7PgrkR160d',
}
headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.toutiao.com/',
    'sec-ch-ua': '"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
    # 'cookie': 'tt_webid=7615462379279468059; gfkadpd=24,6457; ttcid=dced34778b014bf08c0d443cca4dc05337; local_city_cache=%E5%AE%A3%E5%9F%8E; _ga=GA1.1.900364780.1780476009; csrftoken=a7c6ecb71e5a7f02a3e821051e0a4ad5; s_v_web_id=verify_mpxtg0xy_eLSwA5xq_kx6W_40YZ_By01_01dkqEurjOGQ; ttwid=1%7CKtCpKwebI5vBzhw9cw2LHedPs48Al74pO7_7wXGSXQo%7C1780487006%7Cf23e60de5db11bd5f9f4aedcf54f13ca817bf71de26e0a705d8e2544e37e44b6; _ga_QEHZPBE5HH=GS2.1.s1780487007$o3$g0$t1780487007$j60$l0$h0; tt_scid=KuWUNAdCTSDF-NIfozHleg4uql8uETpOr6m8G7ZQAgbnH88N0GEUeb6iH.7PgrkR160d',
}

params = {
    'channel_id': '3431225546',
    'min_behot_time': '0',
    'offset': '0',
    'refresh_count': '1',
    'category': 'pc_profile_channel',
    'client_extra_params': '{"short_video_item":"filter"}',
    'aid': '24',
    'app_name': 'toutiao_web',
    'msToken': 'lTg5Pycx-E2YKjB0tC6kePKvhZrR3WD5AxNjhXVyTZtFYAUIK9mTqWPgrEMvfAixGJwVOKGQbVrCzEPl8SGnBzhT-xtaV_KS6WjMm4mm7CadWhCf4NEQT6qmaiYsP-Q5',
}

# 错误点1：删掉手动拼接msToken，urlencode自动携带
param_str = urlencode(params)

# 加载js，增加异常捕获
try:
    with open('a_bogus.js','r',encoding='utf-8') as f:
        js_code = f.read().replace('\xa9','')
    ctx = execjs.compile(js_code)
    a_bogus = ctx.call('get', param_str)
    print("生成的a_bogus：", a_bogus) # 打印签名，排查是否为空
    params['a_bogus'] = a_bogus
except Exception as e:
    print("JS执行报错：", e)
    exit()

url='https://www.toutiao.com/api/pc/list/feed'
# 增加状态码打印
resp = requests.get(url, params=params, cookies=cookies, headers=headers)
print("响应状态码：", resp.status_code)
print("接口返回数据：", resp.text)