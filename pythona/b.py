import pandas
import requests
try:
    from secret_config import QIDIAN_COOKIE, EPUBIT_ACW_TC
except ImportError:
    QIDIAN_COOKIE = ""
    EPUBIT_ACW_TC = ""
'''
def main():
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Connection": "keep-alive",
        "Referer": "https://yiqifu.baidu.com/g/aqc/joblist?q=%E7%94%9F%E7%89%A9",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36",
        "X-Requested-With": "XMLHttpRequest",
        "sec-ch-ua": "\"Not;A=Brand\";v=\"8\", \"Chromium\";v=\"150\", \"Google Chrome\";v=\"150\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\""
    }
    cookies = {
        "BIDUPSID": "BA34D4ACB1CDBB4C217C741A2A36ED69",
        "PSTM": "1783223751",
        "BAIDUID": "BA34D4ACB1CDBB4C217C741A2A36ED69:FG=1",
        "BAIDUID_BFESS": "BA34D4ACB1CDBB4C217C741A2A36ED69:FG=1",
        "ZFY": "rwdiDCI8psIuRiZHJciydhwlg:AI6blhQTnO30prNftg:C",
        "H_PS_PSSID": "63140_67862_71138_71185_71288_71299_71318_71359_71357_71453_71447_71437_71243_71535_71537_71533_71545_71562_71560_71553_71556_71567_71586_71637_71603_71644_71652_71499_71664_71682_71718_71748_71792_71723_71759_71694_71809_71815_71837_71898_71912_71907_71922_71966_71987_71973_71945_71943_71936_71949_71930_71927_71999_72014_72018_72027_72041_71947_71933_72058_72072_72068",
        "BDUSS": "1zLVVjUGVQaEtUZnkwcn5ELWtCUXREbn5OfkZ0RmRabUN6czRLOTBKMnlxSVZxRVFBQUFBJCQAAAAAAAAAAAEAAAChtL~xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALIbXmqyG15qRy",
        "BDUSS_BFESS": "1zLVVjUGVQaEtUZnkwcn5ELWtCUXREbn5OfkZ0RmRabUN6czRLOTBKMnlxSVZxRVFBQUFBJCQAAAAAAAAAAAEAAAChtL~xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALIbXmqyG15qRy",
        "RT": "\"z=1&dm=baidu.com&si=54fc7d79-38f0-40b6-82fe-6a3f07503225&ss=mrt86owy&sl=k&tt=vp9&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=8jgi&ul=8v5t&hd=8v5z\"",
        "clue_site": "pc",
        "log_guid": "511720f1ce836262c80df499c9cd8157",
        "Hm_lvt_37e1bd75d9c0b74f7b4a8ba07566c281": "1784611623",
        "HMACCOUNT": "11D04CCFC2851666",
        "log_first_time": "1784615084754",
        "Hm_lpvt_37e1bd75d9c0b74f7b4a8ba07566c281": "1784617274",
        "log_last_time": "1784617287043"
    }
    url = "https://yiqifu.baidu.com/g/aqc/joblist/getDataAjax"
    params = {
        "q": "生物",
        "page": "2",
        "district": "100000",
        "salaryrange": ""
    }
    res = requests.get(url, headers=headers, cookies=cookies, params=params)
    # print(res.text)  文本
    # print(res)   状态码200
    data=res.json()
    jobs=[]   #列表
    for i in data['data']["list"]:
        # print(i)
        job={}   #自定义字典
        job['城市']=i['city']
        job['公司']=i['company']
        job['学历']=i['edu']
        job['经验']=i['exp']
        job['薪资']=i['salary']
                                    # 替换   旧     新
        job['岗位名称']=i['jobName'].replace('<em>','').replace('</em>','')
        #岗位详情
        jobId=i['jobId']
        bid=i['bid']
        url_detail=f'https://yiqifu.baidu.com/g/aqc/jobDetailAjax?jobId={jobId}&bid={bid}'
        res_detail=requests.get(url_detail,headers=headers,cookies=cookies)
        detail=res_detail.json()
        job['详情']=detail['data']['desc']
        print(job)
        #字典添加到列表
        jobs.append(job)
    #保存excel
    df=pandas.DataFrame(jobs)
    df.to_excel('职位信息.xlsx',index=False)
    print('保存完毕')
main()
'''''''''
from bs4 import BeautifulSoup
import os
import time
'''''''''
#音乐
def musics():
    # url='https://music.163.com/discover/toplist?id=3779629'
    url='https://music.163.com/playlist?id=17880091965'
    head = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36'
    }
    res = requests.get(url, headers=head)
    soup = BeautifulSoup(res.text, 'html.parser')
    # print(res.text)
    a_s=soup.find_all('a',href=True)
    index=0   #设置索引以控制次数
    for a in a_s:
        href=a['href']    #获取a标签href属性
        # print(href)
        if 'song?' in href and '$' not in href:     #筛选这种：/song?id=3399839173
            # print(href)
            index += 1
            if index > 20:
                break
            #获取歌曲id
            id=href.split('=')[-1]   #切割:'='后变为两部分''和''
            # print(id)
            name=a.text
            # print(name)
            print(id,name)
            url_song=f'https://music.163.com/song/media/outer/url?id={id}.mp3'
            res_song=requests.get(url_song,headers=head)
            path='音乐'
            if not os.path.exists(path):
                os.mkdir(path)
            #拼接歌曲保存路径
            path=f'{path}/{name}.mp3'
            #保存
            with open(path,'wb')as f:
                f.write(res_song.content)
            print(f'{name}---保存完毕')
musics()
'''''''''
'''
#小说
def book():
    bookid=input('请输入要看的书名id：')
    url=f'https://www.qidian.com/book/{bookid}/'
    head = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36',
        'cookie': QIDIAN_COOKIE
    }
    res=requests.get(url,headers=head)
    # print(res.text)
    soup=BeautifulSoup(res.text,'html.parser')
    title=soup.find('h1',id='bookName').text
    # print(title)
    a_s=soup.find_all('a',class_='chapter-name')
    index=0
    for a in a_s:
        index+=1
        if index > 4:
            continue
        # print(a)
        #取出章节链接
        href=a['href']
        # print(href)
        #取出章节名
        name=a.text
        # print(href,name)
        noval=f'https:{href}'
        detail=requests.get(noval,headers=head)
        # print(detail.text)   #正文
        sou=BeautifulSoup(detail.text,'html.parser')
        ps=sou.find_all('p',class_=False)
        if not os.path.exists(title):
            os.mkdir(title)
        path=f'{title}/{index} {name}.txt'
        with open(path,'w',encoding='utf-8')as f:
            for p in ps:
                # print(p.text)
                f.write(p.text+'\n')
        print(f'{name}---保存完毕')
book()
'''
'''
def shu():
    page=int(input('请输入要了解的页数（一页20本书）：'))
    books=[]
    for m in range(1,page+1):
        headers = {
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9",
            "Connection": "keep-alive",
            "Origin-Domain": "www.epubit.com",
            "Referer": "https://www.epubit.com/books",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36",
            "X-Requested-With": "XMLHttpRequest",
            "sec-ch-ua": "\"Not;A=Brand\";v=\"8\", \"Chromium\";v=\"150\", \"Google Chrome\";v=\"150\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\""
        }
        cookies = {
            "Hm_lvt_335dd6fa5d923b403ef636de92768dea": "1784882769",
            "Hm_lpvt_335dd6fa5d923b403ef636de92768dea": "1784882769",
            "HMACCOUNT": "B5FBEC22C7C6B94A",
            "gr_user_id": "0daa6d30-ddfb-46fa-8e3d-e9c66c073a2a",
            "Hm_lvt_8ff3cd19706f65b6b82041b04c9270ba": "1784882771",
            "Hm_lpvt_8ff3cd19706f65b6b82041b04c9270ba": "1784882771",
            "Hm_lvt_1e6ee218f5d7b8801b81556440a4e79f": "1784882775",
            "Hm_lpvt_1e6ee218f5d7b8801b81556440a4e79f": "1784882775",
            "b59341ccb802cc42_gr_session_id": "811edf51-f33e-4788-b27d-6eae678dbd23",
            "b59341ccb802cc42_gr_session_id_sent_vst": "811edf51-f33e-4788-b27d-6eae678dbd23",
            "acw_tc": EPUBIT_ACW_TC
        }
        # url = "https://www.epubit.com/pubcloud/content/front/portal/getUbookList"
        url=f'https://www.epubit.com/pubcloud/content/front/portal/getUbookList?page={m}&row=20&=&startPrice=&endPrice=&tagId='
        params = {
            "page": str(m),
            "row": "20",
            "": "",
            "startPrice": "",
            "endPrice": "",
            "tagId": ""}
        res = requests.get(url, headers=headers, cookies=cookies, params=params)
        # print(res.text)
        # print(res)
        soup=BeautifulSoup(res.text,'html.parser')
        data=res.json()

        for i in data['data']['records']:
            # print(i)
            book={}
            book['书名']=i['name']
            book['作者']=i['authors']
            book['ISBN']=i['isbn']
            book['出版时间']=i['publishDate']
            book['类型']=i['tagNames']
            book['价格']=i['price']
            book['封面URL']=i['logo']
            code=i['code']
            url_detail=f'https://www.epubit.com/pubcloud/content/front/portal/getBookContentDetail?code={code}'
            res_detail=requests.get(url_detail,headers=headers,cookies=cookies)
            detail=res_detail.json()
            book['详情']=detail['data']['resume']
            books.append(book) #字典添加到列表
            # print(book)
        time.sleep(1)
    df=pandas.DataFrame(books)
    df.to_excel('书籍.xlsx',index=False)
    print('保存完毕')

shu()
'''
















