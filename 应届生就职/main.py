import requests
import hmac
import time
from urllib.parse import urlencode
#version=2.3.5&api_key=xy&timestamp=1780318656&jobArea=010000%2C020000%2C040000&degree=&jobTerm=&workYear=&salaryType=&companyType=&companySize=&industryType=&requestId=&pageSize=20&pageNum=1&functionType=A0MP
# 1. 固定业务参数
data = {
    "version": "2.3.5",
    "api_key": "xy",
    "jobArea": "010000,020000,040000",
    "degree": "",
    "jobTerm": "",
    "workYear": "",
    "salaryType": "",
    "companyType": "",
    "companySize": "",
    "industryType": "",
    "requestId": "",
    "pageSize": 20,
    "pageNum": 1,
    "functionType": "A0MP"
}

# 2. 统一时间戳（只取一次，避免时差）
ts = str(int(time.time()))
data["timestamp"] = ts

# 3. HMAC-SHA256 签名函数
SECRET_KEY = "lhs3ayggr7fc00sjgskaupe6nrrlxod9tl1ct7hhdivvzdd2kj6hurj3fukhnt3r".encode("utf-8")

def get_sign(path, query_dict):
    # 关键：用 urlencode 自动完成 URL 编码，和 requests 行为一致
    query_str = urlencode(query_dict)
    sign_source = f"{path}?{query_str}"
    h = hmac.new(SECRET_KEY, sign_source.encode("utf-8"), digestmod="sha256")
    return h.hexdigest()

# 4. 接口路径 + 地址
api_path = "/open/noauth/job-v2/recommend"
url = "https://youngapi.yingjiesheng.com" + api_path

# 5. 计算签名
sign = get_sign(api_path, data)

# 6. 请求头
headers = {
    'sign': sign,
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    'user-token': '0f6553c1479131a27026f8ba12a12261',
    'uuid': '091a7814df21582a016975e86de44955',
}

# 7. 发起请求
resp = requests.get(url, params=data, headers=headers)
print("状态码：", resp.status_code)
print("响应内容：")
print(resp.text)