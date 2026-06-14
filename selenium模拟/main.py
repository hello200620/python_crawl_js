import os
from selenium import webdriver

# 获取项目根目录的绝对路径
PRO_DIR = os.path.dirname(os.path.abspath(__file__))

def driver_sig(html_file):
    # 创建 Chrome 浏览器选项配置
    option = webdriver.EdgeOptions()
    # 禁用自动化控制特征，避免被网站检测为爬虫
    option.add_argument('--disable-blink-features=AutomationControlled')
    # 无头模式，浏览器在后台运行不显示界面
    option.add_argument("--headless=new")
    # 禁用GPU减少报错
    option.add_argument("--disable-gpu")
    # 创建 Chrome 浏览器实例
    driver = webdriver.Edge(options=option)
    # 打开本地 HTML 文件（拼接完整路径）
    driver.get(PRO_DIR + '\\' + html_file)
    return driver


# 使用示例
html_file = 'exe.html'
driv = driver_sig(html_file)

# 执行 HTML 文件中的 JavaScript 函数并获取返回值
exe_function="window.aaa()"
result=driv.execute_script(f'return {exe_function}')
print(result)
#传参
exe_function="window.bbb(arguments[0])"
args="hello"
result=driv.execute_script(f'return {exe_function}',args)
print(result)

driv.quit()