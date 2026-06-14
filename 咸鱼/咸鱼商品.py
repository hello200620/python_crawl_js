import requests,re,time,execjs
from openpyxl import Workbook

class Spider(object):
    def __init__(self):
        #目标网址
        self.url='https://h5api.m.goofish.com/h5/mtop.taobao.idlemtopsearch.pc.search/1.0/'
        #请求头
        self.headers = {
            'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
            'cookie':'cookie2=1372440d421945e9a2d34c9db242ca8f; _samesite_flag_=true; t=1e75aa8dbc9ef4d7df7a48f8ea2a2e07; _tb_token_=5e9e3a9e77dee; xlly_s=1; sgcookie=E1007vId%2BCpF5b7iQ4qlnLH64ohG6F5VSkV%2BWQl3xLwKxaj7yd%2B4B1LdBe%2BXHaiEcBesrp1N2m%2FkXxM8j943wqft8yKRM7fiKHcI8xbiiWvjFohNH%2FC7zpGLfkkJb7x0ILQi; tracknick=xy038770937108; csg=bcb6516d; unb=2218599915017; cna=9fCNIlRx4m0BASQIhESRwwto; mtop_partitioned_detect=1; _m_h5_tk=a5ec31065dfc79ef044b52b3ff54aa2c_1778852325632; _m_h5_tk_enc=bdb07d09ac2b2e6c903dad8aaad9ef7c; tfstk=gqUIh4fADpvB8R5dep5wGJH5EFu53172NQG8i7Lew23peLFxQJkE8_bSeJDa8vPEJYL7U7zUUzNkPbF8E6DPtGP3t40R3tP5uWVn0_k9wsk-6_hSZpCZvFj5-G0R3t7NuWVnr4FzdOkSX5HiNbp-v8KtXbMt9bhLeAntMjJKy4eR1chmGYKK9Up9Xbkte438edCsZAhKy4e861GoMvYI_6MgO_vhJERAZhPICUL85fBoHW6BPfztOGMbOA6AEPT-AxFKCUBU-KcnFA4AQGNgIkeEs8_fCqE0CzixPw9mOlFjWvuAoIMTR7asxlJpvjgIdmUKYZC890E_52zdEnVa1vnj7lSGL0uQdoDmvGXgF5MUeyi9dOkz05zKf-Bw58m72yuTJOQf4WTqh9VwVCiDPfMV11tkqlpZDOpIwxBKvfcNU11607mKsfMV11tkqDhi_7511nPl.'
        }
        #创建excel
        self.wb=Workbook()
        #获取当前操作的表对象
        self.ws=self.wb.active
        #设置表头
        self.ws.append(['标题','地区','价格(rmb)','商品ID'])

    def parse_get_sign(self,t,data):
        # d.token + "&" + j + "&" + h + "&" + c.data
        token=re.findall(' _m_h5_tk=(.*?)_',self.headers['cookie'])[0]
        #拼接加密参数
        aes_str=token+"&"+t+"&"+"34839810"+"&"+data
        #调用js文件获取加密请求行参数
        with open('sign.js','r') as f:
            ctx=execjs.compile(f.read())
            sign=ctx.call('i',aes_str)
            return sign


    def parse_start_url(self):
        #获取当前时间戳
        t=str(int(time.time()*1000))
        #请求体
        data = {
            'data': '{"pageNumber":1,"keyword":"女装","fromFilter":false,"rowsPerPage":30,"sortValue":"","sortField":"","customDistance":"","gps":"","propValueStr":{},"customGps":"","searchReqFromPage":"pcSearch","extraFilterValue":"{}","userPositionJson":"{}"}',
        }
        #请求头
        params = {
            'jsv': '2.7.2',
            'appKey': '34839810',
            't': t,
            'sign': self.parse_get_sign(t,data['data']),
            'v': '1.0',
            'type': 'originaljson',
            'accountSite': 'xianyu',
            'dataType': 'json',
            'timeout': '20000',
            'api': 'mtop.taobao.idlemtopsearch.pc.search',
            'sessionOption': 'AutoLoginOnly',
            'spm_cnt': 'a21ybx.search.0.0',
            'spm_pre': 'a21ybx.search.searchInput.0',
        }
        resp = requests.post(
            url=self.url,
            params=params,
            headers=self.headers,
            data=data,
        ).json()
        return resp

    def parse_response_data(self,resp):
        items=resp['data']['resultList']
        for item in items:
            # 1. 提取主标题
            title = item['data']['item']['main'].get('exContent', {}).get('title', '无标题')
            # 2. 提取价格
            price = item['data']['item']['main'].get('exContent', {}).get('detailParams', {}).get('soldPrice', '无价格')
            # 3. 提取地区
            area = item['data']['item']['main'].get('exContent', {}).get('area', '无地区')
            # 4. 提取想要人数 (从clickParam里取)
            id= item['data']['item']['main'].get('exContent', {}).get('itemId', '无id')
            #将数据加入表单
            self.ws.append([title,area,price,id])

    def parse_save_data(self):
        #最终存入磁盘
        self.wb.save('淘宝.xlsx')
        print("数据保存完成！")

if "__main__" == __name__:
    s=Spider()
    resp=s.parse_start_url()
    s.parse_response_data(resp)
    s.parse_save_data()