import numpy as np
from openpyxl import Workbook
from openpyxl import load_workbook  #读取
import os
#                           字体   对齐方式
from openpyxl.styles import Font,Alignment,Side,Border
from openpyxl.chart import BarChart,Reference
#side：边框一边 不独自使用
#Border：表示完整四边 有四个side

def excelwrite():
    #创建Excel
    wb=Workbook()
    #默认第一个sheet
    ws=wb.active
    #more workbook
    wss=wb.create_sheet('sheet1')
    titles=['ID','姓名','年龄','职业']
    ws.append(titles)
    wss.append(titles)
    users=[
        [1,'张三',18,'学生'],
        [2,'李四',17,'罪犯'],
        [3,'王五',19,'圣人']
    ]
    #表1
    for i in users:
        ws.append(i)
    # ws.append(user1)
    # ws.append(user2)
    # ws.append(user3)
    for i in users:
        wss.append(i)
    #直接添加 1
    wss['A5']=4
    wss['B5']='老六'
    wss['C5']=16
    wss['D5']='刺客'
    #直接添加 2
           #行       列       值
    ws.cell(row=5,column=1,value=4)
    ws.cell(row=5,column=2,value='七七')
    ws.cell(row=5,column=3,value=15)
    ws.cell(row=5,column=4,value='皇帝')

    wb.save('个人信息.xlsx')
    print('保存完毕')

# excelwrite()
def readEccel():
    lwb=load_workbook('个人信息.xlsx')
    #默认工作表Sheet
    sheet=lwb.active
    #表名指定
    sheet1=lwb['sheet1']
    #读取all表格
    sheets=lwb.worksheets

    # print(sheet)
    # for i in sheet:  #行
    #     # print(i)   #单元格
    #     for j in i:
    #         print(j.value,end='    ')       #value值
    #     print()
    # print('='*20)
    # for i in sheet1:  #行
    #     # print(i)   #单元格
    #     for j in i:
    #         print(j.value,end='    ')       #value值
    #     print()
    #遍历all表格
    for sheet in sheets:
        print(f'-----------{sheet.title}------------')
        for row in sheet:
            for cell in row:
                print(cell.value,end='    ')
            print()
    #读取单格值
    val1=sheet1['A1'].value
    print(val1)
    val=sheet.cell(row=2,column=2).value
    print(val)
# readEccel()
def job():
    #读取
    lwb=load_workbook('工资明细.xlsx')
    sheet=lwb['Sheet']
    index=0
    path='工资明细'
    if not os.path.exists(path):
        os.mkdir(path)
    #遍历
    for row in sheet:
        index+=1
        #跳过前三行
        if index<3:
            continue
        # if index>4:
        #     continue
        if index==3:
            title=[]
            for t in row:
                title.append(t.value)
        res=[]
        for cell in row:
            # print(cell.value,end='    ')
            #拆分
            res.append(cell.value)
        print()
        # print(res)
        createxcel(res,title,path)
def createxcel(res,title,path):
    #创建样式    字体样式    大小     是否加粗
    font=Font(name='宋体',size=12,bold=True)
    #                    水平对齐  》   ‘居中’    《  垂直对齐   是否自动换行
    align=Alignment(horizontal='center',vertical='center',wrapText=True)
    #           细边框         黑    16进制颜色码
    side=Side(style='thin',color='000000')
    border=Border(top=side,right=side,bottom=side,left=side)

    print(res,title)
    wb=Workbook()
    #添加数据
    sheet=wb.active
    sheet.append(title)
    sheet.append(res)
    # by 坐标 绑定样式
    zimu='ABCDEFGHIJKL'
    for i in range(1,3):  #1,2
        for j in zimu:
            weizi=f'{j}{i}'
            sheet[weizi].font=font
            sheet[weizi].alignment=align
            sheet[weizi].border=border
    #保存
    name=res[1]
    wb.save(f'{path}/{name}.xlsx')
    print(f'{name}保存完毕')
# job()

def Bar():
    wb = Workbook()
    ws = wb.active
    rows = [
        ['id', '手机', '电脑'],
        [1, 20, 30],
        [2, 30, 50],
        [3, 40, 60],
        [4, 50, 70],
        [5, 60, 80],
        [6, 90, 95]
    ]
    for row in rows:
        ws.append(row)
    # 创建柱状图
    bar = BarChart()
    bar.type = 'col'
    bar.title = '标题'
    bar.x_axis.title = 'id'
    bar.y_axis.title = '值'

    # 数据区域：手机、电脑两列数值
    data = Reference(ws, min_col=2, min_row=1, max_col=3, max_row=len(rows))
    # X轴分类标签（id列）
    cats = Reference(ws, min_col=1, min_row=2, max_row=len(rows))

    bar.add_data(data, titles_from_data=True)
    bar.set_categories(cats)  # 绑定横轴id

    ws.add_chart(bar, 'E1')
    wb.save('柱状图.xlsx')
    print('保存完毕')
# Bar()
def grade():
    wb=Workbook()
    ws=wb.active
    font=Font(name='宋体',size=12,bold=True)
    align=Alignment(horizontal='center',vertical='center',wrapText=True)
    side=Side(style='thin',color='000000')
    border=Border(top=side,right=side,bottom=side,left=side)
    title=['学号','姓名','数学','英语','物理']
    ws.append(title)
    students=[
        [1,'张三','85','92','78'],
        [2,'李四','92','88','95'],
        [3,'王五','78','85','90']
    ]
    for s in students:
        ws.append(s)
    sheet=wb.active
    zimu='ABCDE'
    for i in range(1,5):  #1,2,3,4
        for j in zimu:
            weizi=f'{j}{i}'
            sheet[weizi].font=font
            sheet[weizi].alignment=align
            sheet[weizi].border=border
    wb.save('学生成绩表.xlsx')
    print('保存完毕')
# grade()
import pandas as pd
'''
excel=pd.read_excel('个人信息.xlsx',None)   #默认
print(excel)    
print(excel['sheet1'])  #指定
data=pd.read_excel('个人信息.xlsx','sheet1')    #指定
#创建写入对象
write=pd.ExcelWriter('text1.xlsx')
#写入配置       指定对象        设置表名    取消索引
data.to_excel(write,sheet_name='表一',index=False)
write._save()
print('保存完毕')
'''
data={
'name': ['张三', '李四', '王五', '赵六', '田七', '周八', '何九'],
'chinese': [18, 53, 67, 63, 39, 70, 94],
'math': [82, 63, 41, 59, 46, 39, 58],
'english': [68, 52, 90, 86, 60, 98, 64],
'rank': [5, 6, 4, 3, 7, 2, 1]
}
#创建并传参
df=pd.DataFrame(data)
# print(df)
#写入
df.to_excel('DFtoExcel.xlsx',index=False)
# print('保存完毕')


# #    &  ---> (shift+7)   |  ---->   (shift+\)   ~ ----->  (shift+`)
# print(df.info())        #查询综合信息     Non-Null Count  非空值
'''
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 7 entries, 0 to 6
Data columns (total 5 columns):
 #   Column   Non-Null Count  Dtype 
---  ------   --------------  ----- 
 0   name     7 non-null      object
 1   chinese  7 non-null      int64 
 2   math     7 non-null      int64 
 3   english  7 non-null      int64 
 4   rank     7 non-null      int64 
dtypes: int64(4), object(1)
memory usage: 412.0+ bytes
None
'''
'''
#查看特定数据  单列
print(df['chinese'].values)
print(df['chinese'])
查询统计信息
print(df.describe())        #count  mean 平均值   std 标准差   min    25% 第一四分位数   50%    75%   max 最值
快速查询
print(df.head())  #默认前五
print(df.head(3))  #指定前三
print(df.tail())   #默认后五
print(df.tail(3))  #指定后三
print(df.index)  #行索引
print(df.index.values)  #行索引的值
print(df.columns)   #列索引   
print(df.columns.values)    #列索引的值
'''
'''
#使用索引器访问数据   行标签 和 列标签
print(df.loc[0])    #行标签为0行的数据
print(df.loc[:,'math']) #访问指定列所有行
print(df.loc[1,'chinese'])  #第一行指定数据
print(df.loc[[1,4],['name','english']])  #多个值
print(df.loc[1:4,'name':'english'])  #区间
#*****筛选*****
print(df.chinese>60)    #  T  F
print(df[df.chinese>60])
print(df.loc[(df.chinese<60) & (df.math<60)])
print(df.loc[(df.chinese>60) | (df.math>60)])
print(df.loc[~(df.english<60)])
print(df.iloc[0])  #第0行
print(df.iloc[:,3]) #第3列
print(df.iloc[0,1])  #第0行第1列
print(df.iloc[[0,2],[1,3]])  #第0行 和 第2行 的 第1列 和 第3列数据
print(df.iloc[0:4,1:4])  #第0行 到 第4行 的 第1列 到 第4列数据
print(df.loc[[0,2,10]])  #KeyError: '[10] not in index'
print(df.iloc[0:2])
#重塑索引
print(df.reindex(index=[0,2,10]))  #设置填充值               #NaN填充  非数值
print(df.reindex(index=[0,2,10],fill_value=0))
print(df.reindex(index=[6,5,4,3,2,1,0],columns=['rank','name','english']))  #顺序
#复制表格
df2=df.copy()
# print(df2)
#修理表格中的值
df2.loc[0,'chinese']=99
df2.loc[0,'chinese']=np.nan
# print(df2)
#删除数据中有缺失的行
drop=df2.dropna()
print(drop)
#删除列
print(df2.dropna(axis=1))
#填充
print(df2.fillna(0))
'''
'''
data={
'name': ['张三', '李四', '王五', '赵六', '田七', '周八', '何九'],
'chinese': [18, 53, 67, 63, 39, 70, 94],
'math': [82, 63, 41, 59, 46, 39, 58],
'english': [68, 52, 90, 86, 60, 98, 64],
'rank': [5, 6, 4, 3, 7, 2, 1],
'team':[1,1,1,2,2,2,3]
}
df=pd.DataFrame(data)
# print(df)
#数据透析表
table=pd.pivot_table(
    data=df,        #数据源
    index='name',   #行索引
    columns='rank',     #列索引
    values=['chinese'],     #需要计算聚合的值
    fill_value=''    #设置填充值
)
# print(table)
#交叉表
cross=pd.crosstab(
    df['name'],
    df['team'],
    margins=True  #总计
)
# print(cross)
#分租
# print(df.groupby('team'))       #<pandas.core.groupby.generic.DataFrameGroupBy object at 0x000001D562D01290>
#转化为列表
lst=df.groupby('team')
# print(lst)
# for i in lst:
#     print(i)
'''
'''
(1,   name  chinese  math  english  rank  team
0   张三       18    82       68     5     1
1   李四       53    63       52     6     1
2   王五       67    41       90     4     1)
(2,   name  chinese  math  english  rank  team
3   赵六       63    59       86     3     2
4   田七       39    46       60     7     2
5   周八       70    39       98     2     2)
(3,   name  chinese  math  english  rank  team
6   何九       94    58       64     1     3)
'''
# col=df.groupby('team')[['chinese','math','english']].mean().astype(int)   #平均值
# col=df.groupby('team')[['chinese','math','english']].sum().astype(int)    #求和
# print(col)
# print(df.shape)  #元组 行列数
'''
data = {
     "name": ["张三", "李四", "王五", "李四", "王五", "王五", "赵六"],
     "chinese": [18, 53, 67, 63, 39, 79, 94],
     "math": [82, 63, 41, 59, 46, 39, 58],
     "english": [68, 52, 90, 86, 60, 98, 64],
     "week": ["周一", "周二", "周二", "周二", "周二", "周二", "周二"]
 }
df=pd.DataFrame(data)
print(df)
print(df.loc[:,'name'])
print(df.loc[0])
print(df.loc[0:1])
print(df.loc[[0,6],['name','math','english']])
print(df.iloc[0])
print(df.iloc[0,0])
'''










































































































































































