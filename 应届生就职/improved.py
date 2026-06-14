import hashlib
from openpyxl import Workbook
import requests,time,hmac
from urllib.parse import urlencode



class Spider(object):
    hmac256_key = "lhs3ayggr7fc00sjgskaupe6nrrlxod9tl1ct7hhdivvzdd2kj6hurj3fukhnt3r".encode("utf-8")

    def get_sign(self,data):
        query_str = urlencode(data)
        aef_data=f"{self.api_path}?{query_str}".encode("utf-8")
        sign = hmac.new(self.hmac256_key,aef_data,hashlib.sha256).hexdigest()
        return sign

    def __init__(self):
        self.url='https://youngapi.yingjiesheng.com'
        self.api_path = "/open/noauth/job-v2/recommend"
        self.params = {
            'version': '2.3.5',
            'api_key': 'xy',
            'timestamp': str(int(time.time())),
            'jobArea': '010000,020000,040000',
            'degree': '',
            'jobTerm': '',
            'workYear': '',
            'salaryType': '',
            'companyType': '',
            'companySize': '',
            'industryType': '',
            'requestId': '',
            'pageSize': '20',
            'pageNum': '1',
            'functionType': 'A0MP',
        }
        self.headers = {
            'sign': self.get_sign(self.params),
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
            'user-token': '0f6553c1479131a27026f8ba12a12261',#用户账号
            'uuid': '091a7814df21582a016975e86de44955',#固定值
        }
        self.wb=Workbook()
        self.ws=self.wb.active
        self.ws.append(['公司','职位名称','学历要求','工作性质','经验要求','薪水','是否支持远程','ID'])



    def parse_url(self):
        url = self.url+self.api_path
        for page in range(1,200):
            self.params['pageNum'] = page
            self.headers['sign'] = self.get_sign(self.params)
            resp=requests.get(url,params=self.params,headers=self.headers)
            # time.sleep(1)
            data=resp.json()
            if(data['resultbody']['joblist']['items']):
                self.save_data(data)
            else:
                break
            print(f"当前正在保存第{page}页")
        self.save_to_disk()

    def save_data(self,data):
        jobs=data['resultbody']['joblist']['items']
        for job in jobs:
            jobname=job['jobname']
            providesalary=job['providesalary']
            workyear=job['workyear']
            coname=job['coname']
            ctmId=job['ctmId']
            jobterm=job['jobterm']
            isRemoteWork="支持远程办公" if job['isRemoteWork']  else "不支持远程办公"
            degree=job['degree']
            self.ws.append([coname,jobname,degree,jobterm,workyear,providesalary,isRemoteWork,ctmId])

    def save_to_disk(self):
        self.wb.save("计算机工作2.xlsx")
        print("全部完成!!!")


if __name__ == '__main__':
    s=Spider()
    s.parse_url()