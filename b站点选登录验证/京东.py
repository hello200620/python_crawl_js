from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.action_chains import ActionChains
import requests
import base64



class Spider(object):
    def __init__(self):
        self.url = 'https://passport.bilibili.com/login'
        self.web = webdriver.Edge()
        self.web.implicitly_wait(5)
        self.web.maximize_window()
        self.user = "18656387690"
        self.password = "a3132328329"

    def parse_login_page(self):
        self.web.get(self.url)
        time.sleep(1)
        # 输入账号
        self.web.find_element(By.XPATH, '//*[@id="app-main"]/div/div[2]/div[3]/div[2]/div[1]/div[1]/input').send_keys(self.user)
        # 输入密码
        self.web.find_element(By.XPATH, '//*[@id="app-main"]/div/div[2]/div[3]/div[2]/div[1]/div[3]/input').send_keys(self.password)
        # 点击登录
        self.web.find_element(By.XPATH, '//*[@id="app-main"]/div/div[2]/div[3]/div[2]/div[2]/div[2]').click()
        time.sleep(3)
        png_1=self.web.find_element(By.XPATH,'/html/body/div[3]/div[2]/div[6]/div/div/div[1]/div[1]/div[2]').screenshot_as_png
        with open("内.png","wb") as f:
            f.write(png_1)
        png_2=self.web.find_element(By.XPATH,'/html/body/div[3]/div[2]/div[6]/div/div/div[2]/div[1]/div/div[2]/img').screenshot_as_png
        des=self.web.find_element(By.XPATH,'/html/body/div[3]/div[2]/div[6]/div/div/div[2]/div[1]/div')
        with open("外.png","wb") as f:
            f.write(png_2)
        res=self.predict_base64(typeid=27,image_path='外.png',imageback_path='内.png')
        ops=res['result'].split('|')
        for op in ops:
            action = ActionChains(self.web)
            x=op.split(',')[0]
            y=op.split(',')[1]
            action.move_to_element_with_offset(des,int((int(x)-307)*0.4886),int((int(y)-307)*0.4886)).click().perform()
        print(ops)
        self.web.find_element(By.XPATH,'/html/body/div[3]/div[2]/div[6]/div/div/div[3]/a/div').click()


        input("按回车退出")
        self.web.quit()


    def predict_base64(self,typeid, image_path,imageback_path,  username='18656387690', password='Lx123456', timeout=60, retries=3):
        """
        使用 JSON + Base64 提交识别请求。
        - 当类型需要两张图时（如：18 缺口识别、1029/2029 背景匹配旋转、1033 拖动拼图），传入 imageback_path。
        - 注意：HTTP 超时时间建议设置为 60 秒（见文档要求）。
        """
        API_URL = "http://api.ttshitu.com"  # 支持HTTPS
        with open(image_path, "rb") as f:
            b64_image = base64.b64encode(f.read()).decode()
        data = {"username": username, "password": password, "typeid": str(typeid), "image": b64_image}

        if imageback_path:
            with open(imageback_path, "rb") as fb:
                data["imageback"] = base64.b64encode(fb.read()).decode()

        for attempt in range(retries):
            resp = requests.post(f"{API_URL}/predict", json=data, timeout=timeout)
            result = resp.json()
            if result.get("success"):
                # 返回示例：{"result": "AXSZ", "id": "..."}
                return result["data"]
            msg = str(result.get("message", ""))
            # 人工不足/超时等情况重试，避免脚本卡死
            if any(x in msg for x in ["人工不足", "超时", "timeout", "请延长超时时间"]):
                time.sleep(2)
                continue
            return {"error": msg}
        return {"error": "重试仍失败"}



if __name__ == '__main__':
    s = Spider()
    s.parse_login_page()