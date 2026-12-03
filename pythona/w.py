# count = 1
# while count <= 3:
#     print('大家好')
#     count += 1
# num = 1
# sum = 0
# while num <=1000:
#     sum+=num
#     num+=1
# print('从一加到一千的值为：',sum)
# num = 1
# sum = 0
# while num <=10^100:
#     sum+=num
#     num+=1
# print('从1加到10^100的值为：',sum)
# duo=0
# qi=1
# while duo <= 100:
#     print('多玛姆，塔塔开')
#     duo+=1
#     qi=1
# print(duo,qi)
# while True:
#     print('从前有座山，山里有座庙，庙里有个老和尚，他在讲：')
# for i in range(1,5):
#     print('hallow,world')
# article='蜀道难,难于上青天'
# for a in article:
#     print(a)
# table=['chinese','math','English','phycial','chemcial','ecologic','philosophy','PE']
# for t in table:
#     print(t)
# grade={
#     'chinese':100,
#      'math':100,
#      'English':100,}
# for g in grade:
#     print(g,grade[g]) #键值对
#     print(g) #键
#     print(grade[g]) #值
# week=['monday','tuesday','wednesday','thursday','friday','saturday','sunday']
# for i in week:
#     if i == 'saturday':
#         break
#     print(i)   #双休
# for i in week:
#     if i == 'wednesday':
#         print('请假')
#         continue
#     if i == 'saturday':
#         print('周木双休')
#         break
#     print(i,'要上课')
# count = 0
# for year in range(2001,2101):
#     if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#         count += 1
#         print(f'{year}是闰年')
# print(f'21世纪共有{count}个闰年')
# try:
#     n = int(input("请输入一个整数: "))
#     if n % 2 == 0:
#         print("这是偶数")
#     else:
#         print("这是奇数")
# except ValueError:
#     print("输入无效！请输一个整数。")
"""
count = 0
total = 0
passed = 0
while True:
    grade=input(f'请输入第{count+1}个成绩(输入不干了结束）：')
    if grade=='不干了':
        break
    grade=int(grade)
    if grade < 0 or grade > 100:
        print('输入无效! 成绩应在0-100之间。')
        continue
    if grade >=60:
        passed += 1
    count += 1
    total += grade
print('------------------------')
print(f'总人数:{count}')
print(f'总分：{total}')
print(f'总及格数：{passed}')
print(f'平均分：{total / count:.2f}')
print('程序结束')
"""
# count = 0
# total = 0
# passed = 0
#
# while True:
#     user_input = input(f'请输入第{count + 1}个成绩（输入“不干了”结束）：')
#
#     # 检查是否要退出
#     if user_input == '不干了':
#         break
#
#     # 尝试转换为整数
#     try:
#         grade = int(user_input)
#     except ValueError:
#         print('输入无效！请输入一个数字或“不干了”。')
#         continue  # 跳过本次循环，重新输入
#
#     # 检查成绩范围
#     if grade < 0 or grade > 100:
#         print('输入无效！成绩应在 0 到 100 之间。')
#         continue
#
#     # 统计数据
#     if grade >= 60:
#         passed += 1
#     count += 1
#     total += grade
#
# print('------------------------')
# if count > 0:
#     print(f'总人数: {count}')
#     print(f'总分：{total}')
#     print(f'总及格数：{passed}')
#     print(f'平均分：{total / count:.2f}')
# else:
#     print('没有输入任何有效成绩。')
#
# print('程序结束')
# count = 0
# year = 2001
# while year >=2001 and year <2101:
#     if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#         count += 1
#         print(f'{year}是闰年')
#     else:
#         print(f'{year}是平年')
#     year+=1
# print(f'21世纪共有{count}个闰年')
'''
count = 0
total = 1000
while 0 < total <= 1000:
    total -= 7
    count += 1
    print(f"第 {count} 次: {total}")
    if total < 0:
        break
    # if total < 0:
    #     total += 10
    # else:
    #     print('pain')
print(f'总共减了{count}次')
count = 0
total = 1000
'''
# 使用无限循环（可手动添加终止条件，防止无限运行）
'''
while True:
    total -= 7
    count += 1
    print(f"第 {count} 次: {total}",'pain')

    # 当total小于0时，重置为1000
    if total < 0:
        print("total已为负值，重置为1000")
        total = 1000
    # 可选：添加终止条件，比如执行300次后停止（避免无限循环）
    if count >= 300:
        print("达到预设次数，停止循环")
        break

print(f'总共减了{count}次',f'共{count}次pain')
'''










