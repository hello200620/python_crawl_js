from lxml import etree

"""
    / 直接子级，// 任意后代
    /text() 拿文字，/@xxx拿属性
    contains(@class,"xx")模糊类名
    下标从 1 开始
"""

html = '''
<div class="list">
    <div class="item">
        <a href="1.html" title="标题1">文章一</a>
        <span class="price">99</span>
    </div>
    <div class="item">
        <a href="2.html" title="标题2">文章二</a>
        <span class="price">199</span>
    </div>
</div>
'''
tree=etree.HTML(html)

# 所有a标签
a=tree.xpath('//a')
# 取文本 /text()
title = tree.xpath('//a/text()')
# 取属性 /@属性名
href = tree.xpath('//a/@href')

print(a,title,href)

# class=item的div
tree.xpath('//div[@class="item"]')
# title=标题1的a
tree.xpath('//a[@title="标题1"]/text()')

# class包含it的div
tree.xpath('//div[contains(@class,"it")]')
# href包含html的a
(tree.xpath('//a[contains(@href,"html")]/@href'))