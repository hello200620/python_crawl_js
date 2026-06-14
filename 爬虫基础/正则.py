import re
"""
/d 任意数字
/w 字母,数字,下划线
. 所有单个字符,除了/n /r
* 0或多次
+ 1或多次
? 0或1次
"""

context="""Xiaoshuaib has 100 bananas;
Xiaoshuaib has 100 apples;
Xiaoshuaib has 100 jeans;
Xiaoshuaib has 100 oranges;"""

result=re.findall('100 (.*?);',context,re.S)
print(result)

#re.search 返回第一个


