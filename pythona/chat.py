import pyautogui as pg
import time
import pyperclip as pc
from cnocr import CnOcr
import random
import keyboard  # 用于实现按Esc退出循环
key={
    '在吗':['在','不在'],
    '上号':['来了','等会','有事'],
    '111':['没钱','啥事？'],
    '原神':['启动!','好耶！'],
    '666':['基操','包的'],
    '谢谢':['客气','没关系']
}
general=[
    '已读，不回',
    '本人不在，勿扰',
    '嗯嗯',
    '哦哦',
    '好的'
]
obj=CnOcr(det_model_name='naive_det')  ## 全局只初始化一次 OCR 模型，大幅提升速度
pg.FAILSAFE = True
#截图           文件名  后缀名
# pg.screenshot('file1.png')
# pg.screenshot('file2.png',region=(0,0,1080,1560))
# def con():
#     obj=CnOcr(det_model_name='naive_det')
#     img='pic/news1.png'
#     res=obj.ocr(img)
#     for i in res:
#         print(i['text'])
# con()
def reply():
    #打开应用
    loc=pg.locateCenterOnScreen('pic/wechat.png',confidence=0.9)
    #点击
    pg.click(loc)
    while True:
        if keyboard.is_pressed('esc'):
            print("程序已手动退出")
            break
        time.sleep(2)
        try:
            #新消息
            loc_new=pg.locateCenterOnScreen('pic/new2.png',confidence=0.9)
            print('检测到news')
            time.sleep(1)
            if not loc_new:
                print('未检测到新消息')
                continue

            print('检测到新消息，进入聊天窗口')
            time.sleep(1)
            #点进去
            pg.click(loc_new.x+90,loc_new.y)
            print('点击用户头像')
            time.sleep(1)
            #参考系
            smile = pg.locateCenterOnScreen('pic/smile.png',confidence=0.9)
            print('检测到smile')
            time.sleep(1)
            #截图新消息区域 52*246 742*64           tuple中为int
            pg.screenshot('pic/msg.png', region=(int(smile.x + 52), int(smile.y - 246), 742, 64))
            print('截图完毕')
            time.sleep(1)
            img='msg.png'
            res=obj.ocr(img)
            msg=''
            for i in res:
                print('识别到新消息的内容：',i['text'])
                msg += i['text']
            callback=''#初始化回复内容
            found=False
            for k in key:
                if k in msg:
                    print(f'检测到keyword：{msg}')
                    found=True
                    index=random.randint(0,len(key[k])-1)
                    callback=key[k][index]
                    break


            if not found:
                print('未检测到keyword，开始通用回复')
                #获取最后一个索引
                index=random.randint(0,len(general)-1)
                callback=general[index]

            #点击消息框
            pg.click(smile.x+10,smile.y-133)

            time.sleep(1)
            pc.copy(callback)
            pg.hotkey('ctrl','v')
            time.sleep(1)
            pg.press('enter')
            print(f'已发送回复：{callback}')

        except Exception as e:

            print(f'回复流程出错：{e}')

            # 出错也返回聊天列表，避免卡死

            pg.hotkey('alt', 'left')

            time.sleep(1)

reply()



















































