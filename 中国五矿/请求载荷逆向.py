import requests
from hashlib import md5
import time,json,execjs

from openpyxl import Workbook


class Spider(object):
    def __init__(self):
        self.headers =  {
        'Origin': 'https://ec.minmetals.com.cn',
        'Referer': 'https://ec.minmetals.com.cn/open/home/purchase-info',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
        }
        self.cookies = {
            'SUNWAY-ESCM-COOKIE': '29fd4603-b5e7-4ac2-b462-4251a929e6ec',
            '__jsluid_s': '10d8e802631302fdc724f729f44520e4',
            'JSESSIONID': '794C815C102F955971003C9FE12F1CCF',
        }
        self.public_url='https://ec.minmetals.com.cn/open/homepage/public'
        self.start_url='https://ec.minmetals.com.cn/open/homepage/zbs/by-lx-page'
        # 创建excel
        self.wb = Workbook()
        # 获取当前操作的表对象
        self.ws = self.wb.active
        # 设置表头
        self.ws.append(['招标项目','中标公司','时间'])

    #清除gbk空格
    def clean_nbsp(self,obj):
        """递归替换不间断空格 \xa0 为普通空格"""
        if isinstance(obj, str):
            return obj.replace('\xa0', ' ').replace('\u00a0', ' ')
        elif isinstance(obj, dict):
            return {k: self.clean_nbsp(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self.clean_nbsp(v) for v in obj]
        return obj

    #获取rsa加密公钥
    def parse_get_public_key(self):
        """
        获取公钥
        :return: public_key
        """
        resp=requests.post(self.public_url,headers=self.headers,cookies=self.cookies)
        public_key=resp.text
        return public_key

    # 最终存入磁盘
    def parse_save_data(self):
        self.wb.save('中国五矿招标信息.xlsx')
        print("数据保存完成！")

    def parse_start_url(self):
        #编译js加密
        with open('rsa加密.js','r',encoding='utf-8') as f:
            ctx=execjs.compile(self.clean_nbsp(f.read()))
        for page in range(1,100):
            #获取公钥
            public_key=self.parse_get_public_key()
            #执行rsa加密参数
            param=ctx.call('aef1',page,public_key)
            data={
                "param": param
            }
            resp = requests.post(self.start_url, cookies=self.cookies, headers=self.headers, json=data)
            datas=resp.json()['list']
            for item in datas:
                date=item['rq']
                name=item['mc']
                admin=item['dwmc']
                self.ws.append([name,admin,date])
            print(f"第{page}页采集完成----")



if __name__ == '__main__':
    s = Spider()
    s.parse_start_url()
    s.parse_save_data()

