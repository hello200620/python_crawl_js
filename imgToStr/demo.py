from PIL import Image
import pytesseract
# 未配环境变量取消下面注释，替换为你的tesseract真实路径
pytesseract.pytesseract.tesseract_cmd = r"F:\img_to_str\tesseract.exe"
# 打开图片
img = Image.open("img.png")
# 识别英文
text = pytesseract.image_to_string(img, lang="eng")
print("识别结果：\n", text)
