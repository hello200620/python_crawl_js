import os

#路径拼接
paths=["文件1","math",'first_chapter']
path1=os.path.join(*paths)
print(path1)

#获取绝对路径
abs_path=os.path.abspath('bs.py')
print("绝对路径: "+abs_path)

#判断 文件/文件夹 是否存在
path_name='../网易音乐'
if os.path.exists(path_name):
    print(f"{path_name} 存在")
else:
    print(f"{path_name} 不存在")

#判断是文件还是文件夹
path='bs.py'
if os.path.isfile(path):
    print(f"{path}是文件")
elif os.path.isdir(path):
    print(f"{path}是文件夹")

#获取文件夹路径
file_path=os.path.dirname(abs_path)
print("文件夹路径: "+file_path)

#获取文件名含后缀
path_file=os.path.basename(abs_path)
print("文件名: "+path_file)

#拆分成文件名+后缀
path_dir,path_filename=os.path.splitext(abs_path)
print("文件名: "+path_dir,"后缀: "+path_filename)

#获取文件大小
size=os.path.getsize(abs_path)
print(abs_path+f"大小为:{size}Bytes")

#获取创建/修改时间
c_time=os.path.getctime(abs_path)
print(f"创建于{c_time}")
m_time=os.path.getmtime(abs_path)
print(f"修改于{m_time}")

#获取当前工作目录
pwd=os.getcwd()
print(f"当前脚本目录: {pwd}")

#切换工作目录
os.chdir('playwright')
print(os.getcwd())

#创建单级文件夹,上一级目录必须存在
if not os.path.exists("world"):
    os.mkdir("world")

# 创建多级文件夹,加上exist_ok目录存在也不报错
os.makedirs(path1,exist_ok=True)

#只能删除空文件夹
os.rmdir(path1)

#删除文件
if os.path.exists('hello'):
    os.remove('hello')

#返回 文件夹名/文件名 列表
f_list=os.listdir("../咸鱼")
print(f_list)

#递归遍历所有文件
def traverse_folder(dir_path):
    for name in os.listdir(dir_path):
        #获取全路径
        full_path=os.path.join(dir_path,name)
        #如果是文件夹递归进入
        if os.path.isdir(full_path):
            traverse_folder(full_path)
        else:
            print(f"已找到: {full_path}")
traverse_folder("../.venv")

#给 文件/文件夹 重命名
old="文件1"
new="文件2"
os.rename(old,new)

#查看系统
# 判断当前系统
if os.name == 'nt':
    print("当前是 Windows")
elif os.name == 'posix':
    print("当前是 Linux/Mac")

#读取系统环境变量
print(os.environ)

#os常用搭档shutil
import shutil

# 1. 复制文件
shutil.copy("a.txt", "b.txt")

# 2. 移动文件/文件夹
shutil.move("文件1", "playwright")

# 3. 删除非空文件夹（递归删除所有内容）
shutil.rmtree("文件1")































