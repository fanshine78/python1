# def introduce():
#     print('大家好')
# introduce()
# introduce()
# def jia(a,b):
#     print(a + b)
#     return
# jia(5,9)
# def canshu(args):
#     print(args)
# canshu('aabb')
# canshu([1,5,9])
# def yuan(r,pi=3.14):   #给参数设置默认值(放后面）
#     s=pi*(r**2)
#     print('s=',s)
# yuan(9,3.14)
# def jian(a,b):
#     print(a)
#     print(b)
#     return a-b
# #jian(5,2)
# mmm=jian(45,96)
# print(mmm)
# ganzhe='甘蔗节甘蔗节甘蔗节甘蔗节甘蔗节甘蔗节甘蔗节甘蔗节甘蔗节甘蔗'
# gz=ganzhe.split('节')
# print(gz)
# new=''.join(gz)
# print(new)
# num=[1,2,3,4,5,6]
# num.append(7)
# num[6]='x'  #替换
# num.remove(4)    #删除
# print(num)
# num=[3,6,9,5,8,1,4,7]
# num=sorted(num)     #升序
# # print(num)
# num=sorted(num,reverse=True)        #降序
# print(num)
# data=[78,98,95,8,558,5,85,5,4756,55,55,5,14,56]
# print(len(data))   #检测长度
# print(max(data))
# print(min(data))
# grade={'chinese':61,
#        'math':60,
#        'english':65}
# print(grade.keys())
# print(grade.values())
# print(grade.items())  #元组
# for i in grade.keys():
#     print(i)           #遍历键
# for u in grade.values():
#     print(u)              #遍历值
# for k in grade.items():
#     print(k)             #遍历键值对
'''''''''
import random
num=random.random()
print(num)
num3=random.randint(1,100)   #上下包括
print(num3)
data='紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫金紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫金紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫紫金紫紫紫紫紫紫紫紫紫紫紫紫紫紫'
chu=random.sample(data,10)
print(len(data))
print(chu)
'''
import time

'''
import time
# print(time.time())    #从1970.1.1 00:00到现在的时间总秒数
now=time.strftime('%Y-%m-%d %H:%M:%S')
print(now)
''''''
print('---The World---')
time.sleep(1)
print('1秒钟过去了')
time.sleep(1)
print('2秒钟过去了')
time.sleep(1)
print('3秒钟过去了')
time.sleep(1)
print('4秒钟过去了')
time.sleep(1)
print('5秒钟过去了')
time.sleep(1)
print('6秒钟过去了')
time.sleep(1)
print('7秒钟过去了')
time.sleep(1)
print('8秒钟过去了')
time.sleep(1)
print('9秒钟过去了')
time.sleep(1)
print('10秒钟过去了')
time.sleep(1)
print('现在,时间恢复流动')
time.sleep(1)
print('JOJO 胜利之风向着我吹来！')
'''''''
import random
import time

def game():
    while True:
        print('-----welcome play game------')
        start=input('输入yes开始游戏，输入no退出游戏:')
        level=input('请选择难度（1，有手就行 2，坐直玩 3，笑着玩）')
        lv=0
        if level=='1':
            lv=5
        elif level=='2':
            lv=9
        elif level=='3':
            lv=13
        if start=='yes':
            print('====游戏开始====')
            print('请你以最快速度输入后面字母！（3秒后开始！）')
            time.sleep(3)


            data='qwertyuiopasdfghjklzxcvbnm'
            data=random.sample(data,5)
            data=''.join(data)
            print('',data)
            begin=time.time()
            user = input('我的输入：')
            end=time.time()
            shicha=end-begin
            shicha=round(shicha,2)
            if user == data:
                print('success')
                print(f'输入用时{shicha}秒')
                print('跟得上我的思必得吗？')
            else:
                print('菜鸡！还得练！')

        elif start=='no':
            print('====游戏退出====')
            break
        else:
            print('请输入正确内容')
game()
'''''''''
# def my_add(num1,num2):
#     x=num1+num2
#     print(x)
# my_add(4,5)
import pyperclip as pc
import pyautogui as pg
import time
# print(pyautogui.size())
# time.sleep(2)
# print(pg.onScreen(0,0)) #T
# print(pg.onScreen(2560,1600)) #F
#print(pg.position()) #position
# pg.moveTo(1280,800) #move mice
# pg.moveRel(1000,1000,duration=2)
# pg.moveRel(300,400,duration=2)
# pg.moveRel(-300,-400,duration=2)
#pg.click(225,348,clicks=2,button='right',interval=1) #飞雷神
# pg.dragTo(100,100)
# pg.dragRel(300,400)
# pg.scroll(800,100) #turn on上
# pg.scroll(-800,100) #turn up下
# pg.write('asdfghjkl')
#自动输入
# pg.write ('nssbm',interval=0.5)
# pg.press('space')
# pg.hotkey('Win','r')
# pc.copy('')
# pg.press('enter')
# import webbrowser
# url='https://www.suiyil.cn/page/herta_kuru/'
# webbrowser.open(url)
# print(pg.position(1257,1100))
# pg.moveTo(1257,1100)
# pg.click(1257,1100,clicks=100,interval=0.5)
'''
# GPS
def gps():
    while True:
        print(pg.position())
        time.sleep(1)
gps()
'''
from cnocr import CnOcr
ocr=CnOcr()
res=ocr.ocr('pic/libai.png')
print(res)
for i in res[0]['text']:
    print(i)
























































