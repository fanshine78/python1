# a=0.1
# b=0.2
# print(a + b)
import requests
import soupsieve
try:
    from secret_config import TIANQI_APPID, TIANQI_APPSECRET, OICK_KEY_DUTANG, OICK_KEY_LISHI
except ImportError:
    TIANQI_APPID = ""
    TIANQI_APPSECRET = ""
    OICK_KEY_DUTANG = ""
    OICK_KEY_LISHI = ""

'''''''''
def damo1():
    url='https://fastcdn.mihoyo.com/content-v2/hk4e/165203/e54e926895ff13bfdb2eab0fddfa5501_8275674075093037154.png'
    res=requests.get(url)
    with open('pic/ys.png', 'wb')as f:
        f.write(res.content)
    print('保存完毕')
damo1()
'''''''''
#    url='https://jsonplaceholder.typicode.com/posts/1'
'''''''''''''''
def weather_report():
    print('--------天气预报系统-----------')
    url=f'http://pddfps.tianqiapi.com/api?unescape=1&version=v63&appid={TIANQI_APPID}&appsecret={TIANQI_APPSECRET}'
    city=input('请输入你想要查询天气的city:')
    url=f'{url}&city={city}'
    res=requests.get(url)
    res=res.json()
    print(f'日期:{res["date"]}')
    print(f'当前city:{res["city"]}')
    print(f'天气情况:{res["wea"]}')
    print(f'实况温度:{res["tem"]}')
    print(f'风向:{res["win"]}')
    print(f'风力:{res["win_speed"]}')
    print(f'风速:{res["win_meter"]}')
    print(f'湿度:{res["humidity"]}')
    print(f'pm2.5:{res["air_pm25"]}')
    print(f'空气质量等级:{res["air_level"]}')
    print(f'预警内容:{res["alarm"]}')
    print(f'airtips:{res["air_tips"]}')
weather_report()
''''''''''''''''''
''''''#百度首页
def demo2():
    url='https://www.baidu.com/'
    head={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
    }
    res=requests.get(url,headers=head)
    res.encoding='utf-8'
    print(res.text)
demo2()
'''''''''
'''''''''''
def demo3():
    url='https://www.baidu.com/img/PCtm_d9c8750bed0b3c7d089fa7d55720d6cf.png'
    res=requests.get(url)
    with open('pic/baidu.png','wb')as f:
        f.write(res.content)
    print('保存完毕')
demo3()
'''''''''''''''''''''''
from bs4 import BeautifulSoup
'''''''''
def baidu():
    url='https://www.baidu.com'
    head={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
        }

    res=requests.get(url,headers=head)
    res.encoding='utf-8'
    soup=BeautifulSoup(res.text,'html.parser')

    print(res.text)
    print(soup.title.string)#title
''''''''''''

baidu()
''''''
def news1():
    url='https://www.gov.cn/yaowen/liebiao/202607/content_7075766.htm'
    head={
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
        }
    res=requests.get(url,headers=head)
    res.encoding=res.apparent_encoding
    soup=BeautifulSoup(res.text,'html.parser')
    h1=soup.find('h1',id='newstit')
    h1=soup.title.string
    p=soup.find_all('p',style='text-indent: 2em;')
    with open(f'{h1}.txt','w',encoding='utf-8')as f:
        for i in p:
            f.write(i.text+'\n')
    print('保存完毕')
news1()
'''
'''''''''
def demo4():
    url=f'https://api.oick.cn/api/dutang?apikey={OICK_KEY_DUTANG}'
    res=requests.get(url)
    print('毒鸡汤：',res.text)
demo4()
def demo5():
    url=f' https://api.oick.cn/api/lishi?apikey={OICK_KEY_LISHI}'
    res=requests.get(url)
    data=res.json()
    print(f'历史上的今天：{data["day"]}')
    for i in data['result']:
        print(f'具体时日：{i["date"]}')
        print(f'具体事件:{i["title"]}')
    # print(res.text)
demo5()
'''''''''
''''
def news2():
    url='https://www.thepaper.cn/newsDetail_forward_33603664'
    head = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
        }
    res=requests.get(url,headers=head)
    res.encoding=res.apparent_encoding
    soup=BeautifulSoup(res.text,'html.parser')
    #title=soup.find('title').text
    h1=soup.title.string
    # print(res.text)

    ps=soup.find_all('p')
    # for p in ps:
    #     print(p)
    print(h1)    #title
    with open(f'{h1}.txt','w',encoding='utf-8')as f:
        for p in ps:
            # print(p.text)
            f.write(p.text+'\n')
    print('保存完毕')
news2()
'''
'''''''''
def demo2():百度热搜
    url='https://www.baidu.com/'
    head={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
    }
    res=requests.get(url,headers=head)
    res.encoding='utf-8'
    # print(res.text)
    soup=BeautifulSoup(res.text,'html.parser')
    spans=soup.find_all('span',class_='title-content-title')
    for span in spans:
        print(span.text)
demo2()
'''''''''''
'''''''''
def demo():  网页
    html=''    #空字符存储变量
    with open('demo.html','r',encoding='utf-8')as f:
        html=f.read()
        # print(html)   网页content
    soup=BeautifulSoup(html,'html.parser')
    #遍历p
    p_s=soup.find_all('p')
    for p in p_s:
        print(p.text)
    #遍历a
    a_s=soup.find_all('a')
    for a in a_s:
        print(a.text)
        print(a["href"])

demo()
'''''''''
'''''''''
#批量化下载图片
# https://haowallpaper.com/link//common/file/getCroppingImg/18601605145677184  #首页
# https://haowallpaper.com/link//common/file/previewFileImg/18601605145677184  #详细
# 18601605145677184 壁纸id
def img1():
    # search=input('输入关键词：')
    num=int(input('要多少页数（12张一页）：'))
    for i in range(1,num+1):
        # url=f'https://haowallpaper.com/?page={i}&search={search}'
        url=f'https://haowallpaper.com/?page={i}&sortType=3&rows=9'
        head={
            'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
        }
        res=requests.get(url,headers=head)
        soup = BeautifulSoup(res.text, 'html.parser')
        divs=soup.find_all('div',class_='resource-container')
        # print(res.text)
        for div in divs:
            #获取div中img标签 静态图片
            img=div.find('img')
            #获取div中的video标签 动态壁纸
            video=div.find('video')
            #预定义文件名和src变量
            name=''
            src=''
            if img:
                #print(img)
                name='图片-'+img['title']
                src=img['src']
            elif video:
                #print(video)
                name='视频-'+video['title']
                src=video['src']
            src=src.split('/')[-1]
            # print(src,name)
            download(src,name)

def download(src,name):
    url=f'https://haowallpaper.com/link//common/file/previewFileImg/{src}'
    res=requests.get(url)
    save=''
    if '图片' in name:
        save=f'图片/{name}.png'
    elif '视频' in name:
        save=f'视频/{name}.mp4'
    #保存
    with open(save,'wb')as f:
        f.write(res.content)
    print(f'{name}保存完毕')

img1()
'''''''''
def weather_report():
    print('--------天气预报系统-----------')
    url=f'http://pddfps.tianqiapi.com/api?unescape=1&version=v63&appid={TIANQI_APPID}&appsecret={TIANQI_APPSECRET}'
    city=input('请输入你想要查询天气的city:')
    url=f'{url}&city={city}'
    res=requests.get(url)
    res=res.json()
    print(f'日期:{res["date"]}')
    print(f'当前city:{res["city"]}')
    print(f'天气情况:{res["wea"]}')
    print(f'实况温度:{res["tem"]}')
    print(f'风向:{res["win"]}')
    print(f'风力:{res["win_speed"]}')
    print(f'风速:{res["win_meter"]}')
    print(f'湿度:{res["humidity"]}')
    print(f'pm2.5:{res["air_pm25"]}')
    print(f'空气质量等级:{res["air_level"]}')
    print(f'预警内容:{res["alarm"]}')
    print(f'airtips:{res["air_tips"]}')
weather_report()








































