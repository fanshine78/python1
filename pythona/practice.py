import random
import pyautogui as pg
'''  #一键enter
for i in range(1,101):
    pg.press('enter')
'''
'''
i = 1
a = random.randint(1,10)
b = int(input('请输入一个数字：\n'))
while a != b:
    if a > b:
        try:
            print('遗憾!太小了！')
            b = int(input('请再次输入一个数字：'))
        except ValueError as e:
            print(f'输入的不是数字！{e}')
    else:
        try:
            print('遗憾！太大了！')
            b = int(input('请再次输入一个数字：'))
        except ValueError as e:
            print(f'输入的不是数字！{e}')
    i+=1
# print(f'预测{i}次，恭喜你猜中了')
print('预测{}次，恭喜你猜中了'.format(i))
'''
'''
# 保留2位小数
print("{:.2f}".format(3.1415926))    # 3.14

# 千位分隔符
print("{:,}".format(1234567))     # 1,234,567

# 占宽度，右对齐
print("{:8d}".format(123))        # '     123'

# 补0
print("{:06d}".format(123))        # 000123

# 百分比
print("{:.1%}".format(0.756))      # 75.6%
#四舍五入
print("{:.2f}".format(1.564))#   1.56
print("{:.2f}".format(1.566))#   1.57
'''
'''
a = 0.1
b = 0.2
print(a + b)    #0.30000000000000004
'''
# i = 1
# a = random.randint(1,100)
# b = int(input('请输入一个数字：\n'))
# while a != b:
#     if a > b:
#         try:
#             print('遗憾!太小了！')
#             b = int(input('请再次输入一个数字：'))
#         except ValueError as e:
#             print(f'输入的不是数字！{e}')
#     else:
#         try:
#             print('遗憾！太大了！')
#             b = int(input('请再次输入一个数字：'))
#         except ValueError as e:
#             print(f'输入的不是数字！{e}')
#     i+=1
# # print(f'预测{i}次，恭喜你猜中了')
# print('预测{}次，恭喜你猜中了'.format(i))
'''
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 关键：忽略 PATH 里已有的旧 chromedriver.exe（防止再加载150版本）
os.environ["SE_MANAGER_IGNORE_PATH"] = "1"

def baiduhot():
    url = "https://top.baidu.com/board?tab=realtime"
    # Selenium Manager 自动下载匹配 Chrome154 的驱动，不要写 service=s
    web = webdriver.Chrome()
    web.get(url)
    time.sleep(3)

    titles = web.find_elements(By.CSS_SELECTOR, ".category-wrap_iQLoo.horizontal_1eKyQ")
    news_list = []
    for i in titles:
        try:
            title = i.find_element(By.CSS_SELECTOR, ".c-single-text-ellipsis").text
            desc = i.find_element(By.CSS_SELECTOR, ".hot-desc_1m_jR").text
            hotshu = i.find_element(By.CLASS_NAME, "hot-index_1Bl1a").text
            content = f'热搜标题：{title}\n简介：{desc}\n热度指数:{hotshu}\n-------------------------\n'
            news_list.append(content)
        except Exception as err:
            print("单条抓取异常：", err)
            continue

    with open('realtime research.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(news_list))
    for n in news_list:
        print(n)
    print(f'成功写入 {len(news_list)} 条热搜')
    web.quit()

baiduhot()
'''


























































































































































































































































































