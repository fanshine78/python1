#   pip install pyqt5 -i https://pypi.tuna.tsinghua.edu.cn/simple
#   pip install pygame -i https://pypi.tuna.tsinghua.edu.cn/simple
#   pip install pyinstaller -i https://pypi.tuna.tsinghua.edu.cn/simple
import pygame.mixer
from PyQt5.QtWidgets import QWidget,QApplication,QLabel,QMessageBox
from PyQt5 import QtGui,QtWidgets
import sys,random,os,pygame

#初始化Music播放器
pygame.mixer.init()
main_window = None
button_confuse = None
Yes_or_No = 0
# def get_path(relative_path):
#     try:
#         base_path = sys._MEIPASS  # pyinstaller打包后的路径
#     except AttributeError:
#         base_path=os.path.abspath(".") #当前工作目录的路径
#     return os.path.normpath(os.path.join(base_path, relative_path))#返回实际路径
def get_path(relative_path):
    try:
        base_path = sys._MEIPASS  # pyinstaller 打包后的路径
    except AttributeError:
        base_path = os.path.abspath(".")  # 当前工作目录
    return os.path.normpath(os.path.join(base_path, relative_path))
def music_play(music):
    pygame.mixer.music.load(music)
    pygame.mixer.music.play()
def custom_close_event(event):
    if Yes_or_No == 1:
        event.accept()  #接受,运行关闭窗口
    else:                                   #title弹窗标题     弹窗文本
        QMessageBox.information(main_window,'未做回应','小姐姐，请不要逃避!')
        event.ignore()   #忽略，阻止关闭窗口
def show_agree():
    music_play(get_path('./data/踏上旅途 Take the Journey.mp3'))
    global Yes_or_No
    QMessageBox.information(main_window, '欧耶!', '爱你呦!么么哒~')
    Yes_or_No = 1
def show_conside():
    music_play(get_path('./data/水龙吟 Samudrartha.mp3'))
    tips=[
        '你完了,你妈让你嫁给我',
        '你爸也是这么说的',
        '你奶奶也让你嫁给我',
        '你哥哥也同意了,你全家都同意',
        '你闺蜜说嫁给我没错',
        '你爸说不同意就打你',
        '接受现实吧，我会对你好的',
        '你都是我的人了'
    ]
    for tip in tips:
        QMessageBox.information(main_window, '别纠结了!',tip)
def show_confuse():
    music_play(get_path('./data/若我不曾见过太阳.mp3'))
    if button_confuse is None:  # ← 加这行，IDE 就知道下面不为 None
        return
    max_x = main_window.width() - button_confuse.width()
    max_y = main_window.height() - button_confuse.height()
    x = random.randint(0,max_x)
    y = random.randint(0,max_y)
    button_confuse.move(x,y)

def create_main_window():
    global main_window,button_confuse
    #初始化主窗口
    main_window = QWidget()       #创建空白窗口  QWidget是所有GUI（界面）的基类
    main_window.setMinimumSize(800,800)   #窗口宽高
    main_window.setFixedSize(800,800)       #固定
    main_window.setWindowTitle('七夕表白神器')

    main_window.setWindowIcon(QtGui.QIcon(get_path('./data/l.png'))) #设置窗口图标
    lable=QLabel('小姐姐，观察你很久了!Q_Q',main_window)      #添加文案
    lable.setFont(QtGui.QFont('微软雅黑',20))  #字体
    lable.move(140,15)   #move(0-x,0-y)
    #插入图片
    img_lab=QLabel(main_window)
    pixmap=QtGui.QPixmap(get_path('./data/confuse.png'))     #选中并加载图片
    pixmap=pixmap.scaled(600,600)
    img_lab.setPixmap(pixmap)     #添加到标签
    #setGeometry(x,y,width,height)
    img_lab.setGeometry(
        (main_window.width() - pixmap.width()) //2,
        (main_window.height() - pixmap.height()) //2,
        pixmap.width(),
        pixmap.height()
    )
    #agree button
    button_agree=QtWidgets.QPushButton('同意',main_window)
    button_agree.move(80,720)
    button_agree.clicked.connect(show_agree)      #当按钮被点击后，执行show_agree函数

    #consider button
    button_consider=QtWidgets.QPushButton('考虑考虑',main_window)
    button_consider.move(360,720)
    button_consider.clicked.connect(show_conside)
    #confuse button
    # global button_confuse
    button_confuse=QtWidgets.QPushButton('拒绝',main_window)
    button_confuse.move(640,720)
    button_confuse.clicked.connect(show_confuse)
    #重写默认关闭函数
    main_window.closeEvent = custom_close_event

if __name__ == '__main__':          #<-----main + Tab
    app = QApplication(sys.argv)     #先在系统中创建应用程序对象
    create_main_window()    #调用函数创建主窗口
    main_window.show()     #显示窗口
    sys.exit(app.exec_())   #进入事件循环，保持窗口运行


























































































