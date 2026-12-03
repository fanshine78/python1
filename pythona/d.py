import base64

from selenium import webdriver   #导入模拟浏览器操作的模块
from selenium.webdriver.chrome.service import Service  #导入用于创建和管理浏览器驱动的服务类
from selenium.webdriver.common.by import By  #  #导入定位模块
from selenium.webdriver.common.keys import Keys #导入输入按键的模块
#导入鼠标控制模块                   动作链
from selenium.webdriver.common.action_chains import ActionChains
import time
import requests
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#指定路径
s = Service(executable_path=r'D:\chromedriver.exe')
'''''''''
def baidu():
    #实例化浏览器驱动对象
    web = webdriver.Chrome(service=s)
    web.get('https://www.baidu.com/')
    time.sleep(2)
    web.maximize_window()   #最大化窗口
    time.sleep(2)
    web.minimize_window()   #最小化窗口退出
baidu()
'''
'''''''''
def baidunews():
    web=webdriver.Chrome(service=s)
    try:
        web.get('https://news.baidu.com/')
        #最多等待多长时间
        # web.implicitly_wait(5)
        time.sleep(2)
        web.maximize_window()  # 最大化窗口
            #寻找元素       定位            输入内容
        # web.find_element(By.ID,'ww').send_keys('红霞')              #1
        # web.find_element(By.CLASS_NAME,'word').send_keys('红霞')    #2
        # web.find_element(By.CLASS_NAME,value='word').send_keys('红霞')
        # web.find_element(By.NAME,'word').send_keys('红霞')       #3
        # 路径定位 copy full XPATH
        # web.find_element(By.XPATH,'/html/body/div[2]/div[1]/table/tbody/tr/td[2]/table/tbody/tr/td[1]/div/span[1]/input').send_keys('红霞')   #4
        # 属性定位  结合属性值 copy XPATH            #任意唯一元素属性值
        # web.find_element(By.XPATH,'//*[@id="ww"]')#//*[@id="s_ipt_wr"]  #5
        #父级 + 路径
        # web.find_element(By.XPATH,'//*[@id="s_ipt_wr"]/input').send_keys('红霞')  #6
        #多属性结合
        web.find_element(By.XPATH,'//*[@size="42" and @autocomplete="off"]').send_keys('红霞')  #7
        time.sleep(1)
        web.find_element(By.ID,"s_btn_wr").click()      #点击回车
        time.sleep(2)
        #js指令
        js='window.scroll(0,1600)'
        web.execute_script(js)
        time.sleep(1)
        web.find_element(By.CLASS_NAME,"n").click() #下一页
        time.sleep(1)
        # web.execute_script("window.scrollTo(0, document.body.scrollHeight)") #滑到最底部
        # time.sleep(1)
        # web.execute_script('document.documentElement.scrollTop=0')  #滑到最顶部
        # time.sleep(1)
        # web.execute_script("window.scrollBy(0,700)")  #在当前滚动位置基础上，再向下滚动700 像素(相对滑动)
        # time.sleep(1)
        # web.execute_script("window.scrollTo(0,1000)") #精准控制滚动到纵坐标1000像素处
        # time.sleep(1)
        wait = WebDriverWait(web, 10)  # 最长等待10秒
        # search_input = wait.until(EC.presence_of_element_located((By.ID, "ci-area")))
        #在10 秒内如果 ID 为 ci-area 的节点（即搜索框）成功加载出来，就返回该节点；如果超过 10 秒还没有加载出来，就抛出异常。
        search_btn = wait.until(EC.element_to_be_clickable((By.ID, "ci-area")))
        #查找按钮时查找 ID 为 ci-area 的按钮，如果 10 秒内它是可点击的，也就是成功加载出来了，就返回这个按钮节点；如果超过 10 秒还不可点击，也就是没有加载出来，就抛出异常。
    except Exception as e:
        print("出错：", e)
    finally:
        # 运行结束关闭浏览器
        time.sleep(3)
        web.quit()
baidunews()

'''
'''''''''
def news():
    web=webdriver.Chrome(service=s)
    web.get('https://news.baidu.com/')
    time.sleep(2)
    web.find_element(By.ID,'ww').send_keys('台风')
    time.sleep(1)
    # web.find_element(By.ID,'ww').send_keys(Keys.ENTER)
    web.find_element(By.XPATH, '//input[@value="百度一下"]').click()
    time.sleep(1)
news()
'''''''''''
'''''''''
def demo():
    url='https://www.baidu.com/'
    web=webdriver.Chrome(service=s)
    web.get(url)
    time.sleep(2)
    #定位元素
    move=web.find_element(By.NAME,'tj_briicon')
    #创建动作链对象        鼠标悬停使之移动        执行
    ActionChains(web).move_to_element(move).perform()
    #                 右键点击
    ActionChains(web).context_click(move).perform()
    time.sleep(1)
    #跳转网页js指令
    js='window.open("https://bilibili.com")'
    web.execute_script(js)
    time.sleep(3)
demo()
'''
'''''''''
def img():
    try:
        url='https://pic.netbian.com/4kdongman/'
        web=webdriver.Chrome(service=s)
        web.get(url)
        time.sleep(2)
        # web.maximize_window()
        # time.sleep(2)
        #           获取所有匹配图片标签，返回列表
        src=web.find_elements(By.XPATH,'//*[@class="clearfix"]/li/a/img')
        for i in src:
            url_=i.get_attribute('src')
            print(f"图片链接：{url_}")
    except Exception as err:
        print("执行异常：", err)
    finally:
        # 运行结束关闭浏览器
        time.sleep(3)
        web.quit()
img()
'''''''''
# import pandas as pd
# # 创建空列表，存储所有数据
# datas = []
#
# for li in lis:  # 遍历每个房源元素
#     # 解析数据 操作省略
#     # 构建数据字典
#     dict_ = {
#         'title': title, 'info': info, 'village': village,
#         'location': location, 'total_price': total_price,
#     }
#     datas.append(dict_)  # 写入CSV文件
#
# df = pd.DataFrame(datas)
#
# df.to_csv('房天下--广州二手房数据.csv', index=False, encoding='utf-8')
'''''''''
def baiduhot():
    url="https://top.baidu.com/board?tab=realtime"
    web=webdriver.Chrome(service=s)
    web.get(url)
    time.sleep(2)
    titles = web.find_elements(By.CSS_SELECTOR, ".category-wrap_iQLoo.horizontal_1eKyQ")
    news_list=[]
    for i in titles:
        try:
            title = i.find_element(By.CSS_SELECTOR, ".c-single-text-ellipsis").text
            desc = i.find_element(By.CSS_SELECTOR, ".hot-desc_1m_jR").text
            hotshu=i.find_element(By.CLASS_NAME,"hot-index_1Bl1a").text
            content=f'热搜标题：{title}\n简介：{desc}\n热度指数:{hotshu}\n-------------------------\n'
            news_list.append(content)

        except Exception as err:
            print("执行异常：", err)
            continue

    with open('realtime research.txt','w',encoding='utf-8')as f:
        f.write('\n'.join(news_list))
        for n in news_list:
            print(n+'\n')
        print(news_list)    #list+str
        print(f'成功写入 {len(news_list)} 条热搜')
    time.sleep(1)
    web.quit()
baiduhot()
'''''''''
from bs4 import BeautifulSoup
from cnocr import CnOcr
import pandas as pd
import base64
import ddddocr
import re
'''
def login():
    url='https://eduos.roncoos.com/admin/login'
    web = webdriver.Chrome(service=s)
    web.get(url)
    time.sleep(1)
    web.maximize_window()
    time.sleep(2)
    for i in range(3):
        print(f'第{i+1}次登录')
        #格式化
        web.find_element(By.XPATH,'//*[@placeholder="用户名"]').clear()
        web.find_element(By.XPATH,'//*[@placeholder="密码"]').clear()
        web.find_element(By.XPATH, '//*[@placeholder="验证码"]').clear()
        time.sleep(1)
        #输入账号密码
        web.find_element(By.XPATH,'//*[@placeholder="用户名"]').send_keys('13300000000')
        web.find_element(By.XPATH,'//*[@placeholder="密码"]').send_keys('123456')
        time.sleep(1)
        img = get_img(web)
        web.find_element(By.XPATH, '//*[@placeholder="验证码"]').send_keys(img)
        #点击登录
        web.find_element(By.XPATH,'//*[@type="button"]').click()
        time.sleep(2)
        try:
            web.find_element(By.XPATH,'//*[@type="button"]')
            print('登录失败')
        except:
            print('登录成功')
            break
        wait=WebDriverWait(web,10)
        wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "el-breadcrumb__inner")))

    print("已进入主界面,准备进入'常用'选项")
    web.find_element(By.XPATH,value='//*[@class="menu-main"]/ul[2]/div/a').click()
    time.sleep(1)
    rows=web.find_elements(By.CLASS_NAME,"el-table__row")
    print('获取信息')
    orders=[]
    for row in rows:
        cells=row.find_elements(By.TAG_NAME,'td')
        order={}
        order['商品']=cells[0].text.split('\n')[0]
        price_text = cells[0].text.split('\n')[1]  # '￥0.01￥0.01'
        # 用正则匹配所有价格
        prices = re.findall(r'￥\d+\.?\d*', price_text)      #Windows：Alt+0165（小键盘）输出半角 ¥    # ['￥0.01', '￥0.01']
        # 匹配所有带￥的价格
        order['原价'] = prices[1] if len(prices) > 0 else ''
        order['现价'] = prices[0] if len(prices) > 1 else ''

        order['订单号']=cells[1].text
        order['用户手机号']=cells[2].text
        order['实付金额']=cells[3].text
        order['支付方式']=cells[4].text
        order['订单状态']=cells[5].text
        order['客户备注']=cells[6].text
        orders.append(order)
    for m in orders:
        print(m)
    time.sleep(2)
    df=pd.DataFrame(orders)
    df.to_excel('订单数据.xlsx',index=False)
    print('保存完毕')

def get_img(web):
    # img=web.find_element(By.CLASS_NAME,'var-img').get_attribute('src')
    # print(img)
    # 定位验证码图片
    soup=BeautifulSoup(web.page_source)
    img=soup.find('img',class_="var-img")
    # print(img['src'])
    data=img['src']
    #取出图片编码部分
    data=data.split(',')[-1]
    #解码
    data=base64.b64decode(data)
    # print(data)
    #方式一
    with open('pic/yzm.png','wb')as f:
        f.write(data)
    print('图片保存完毕')

    # obj=CnOcr()
    # res=obj.ocr('pic/yzm.png')
    # print(res)
    # print(res[0]['text'])
    # res=res[0]['text']  #type list[]   遍历
    #方式二
    ddd=ddddocr.DdddOcr()
    res=ddd.classification(data)
    print(res)

    #将识别到的验证码返回出去
    return res

login()
'''
#自动登录

'''
def baidu_hot():
    url='https://www.baidu.com'
    web=webdriver.Chrome(service=s)
    web.get(url)
    time.sleep(2)
    #获取网络源码
    soup=BeautifulSoup(web.page_source,'html.parser')
    #bs4
    spans=soup.find_all('span',class_="title-content-title")
    # for span in spans:
    #     print(span.text)
    #属性
    title=web.find_elements(By.CLASS_NAME,"title-content-title")
    for i in title:
        print(i.text)
    pla=web.find_element(By.ID,"chat-textarea").get_attribute('placeholder')
    print(pla)

    web.get("https://chat.baidu.com/")
    # 显式等待元素加载，比time.sleep稳定
    wait = WebDriverWait(web, 10)
    textarea = wait.until(
        EC.presence_of_element_located((By.ID, "chat-textarea"))
    )
    pla = textarea.get_attribute('placeholder')
    print("\n====输入框提示文字====")
    print(pla)

baidu_hot()
'''
# def baiduhot():
#     url="https://top.baidu.com/board?tab=realtime"
#     web=webdriver.Chrome()
#     web.get(url)
#     time.sleep(2)
#     titles = web.find_elements(By.CSS_SELECTOR, ".category-wrap_iQLoo.horizontal_1eKyQ")
#     news_list=[]
#     for i in titles:
#         try:
#             title = i.find_element(By.CSS_SELECTOR, ".c-single-text-ellipsis").text
#             desc = i.find_element(By.CSS_SELECTOR, ".hot-desc_1m_jR").text
#             hotshu=i.find_element(By.CLASS_NAME,"hot-index_1Bl1a").text
#             content=f'热搜标题：{title}\n简介：{desc}\n热度指数:{hotshu}\n-------------------------\n'
#             news_list.append(content)
#
#         except Exception as err:
#             print("执行异常：", err)
#             continue
#
#     with open('realtime research.txt','w',encoding='utf-8')as f:
#         f.write('\n'.join(news_list))
#         for n in news_list:
#             print(n+'\n')
#         print(news_list)    #list+str
#         print(f'成功写入 {len(news_list)} 条热搜')
#     time.sleep(1)
#     web.quit()
# baiduhot()
# def demo2():#百度热搜
#     url='https://www.baidu.com/'
#     head={
#         'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
#     }
#     res=requests.get(url,headers=head)
#     res.encoding='utf-8'
#     # print(res.text)
#     soup=BeautifulSoup(res.text,'html.parser')
#     spans=soup.find_all('span',class_='title-content-title')
#     for span in spans:
#         print(span.text)
# demo2()
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
def baiduhot():
    url="https://top.baidu.com/board?tab=realtime"
    web = webdriver.Chrome()
    web.get(url)
    time.sleep(3)
    titles = web.find_elements(By.CSS_SELECTOR, ".category-wrap_iQLoo.horizontal_1eKyQ")
    news_list=[]
    for i in titles:
        try:
            title = i.find_element(By.CSS_SELECTOR, ".c-single-text-ellipsis").text
            desc = i.find_element(By.CSS_SELECTOR, ".hot-desc_1m_jR").text
            hotshu=i.find_element(By.CLASS_NAME,"hot-index_1Bl1a").text
            content=f'热搜标题：{title}\n简介：{desc}\n热度指数:{hotshu}\n-------------------------\n'
            news_list.append(content)
        except Exception as err:
            print("单条抓取异常：", err)
            continue
    with open('realtime research.txt','w',encoding='utf-8')as f:
        f.write('\n'.join(news_list))
    for n in news_list:
        print(n)
    print(f'成功写入 {len(news_list)} 条热搜')
    web.quit()

baiduhot()


























