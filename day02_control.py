# 依次练习：
# >、<、==、!=、>=、<=
# and、or、not
# if/elif/else
# while
# for
# range(start, stop, step)
# break
# continue
# 尤其注意：
# Python 用缩进表示代码块，一般使用4个空格
# = 是赋值，== 才是比较
# range(1, 5) 得到的是 1、2、3、4，不包含5
# while 中必须改变循环条件，否则可能出现死循环

# ---------------------------------------------------------
# 布尔类型（bool）的定义
# ---------------------------------------------------------
# bool 只有两个值：True（真）和 False（假），首字母必须大写
# bool 是 int 的子类：True == 1，False == 


# is_student = True
# is_working = False
# print(is_student, type(is_student))  # True <class 'bool'>
# print(is_working, type(is_working))  # False <class 'bool'>

# # True 和 False 可以参与数学运算（True 当 1，False 当 0）
# print(True + 1)   # 2
# print(False + 1)  # 1

# # 布尔值也可以由比较运算得到（比较的结果就是 bool 类型）
# age = 18
# result = age >= 18
# print(result, type(result))  # True <class 'bool'>

# # ---------------------------------------------------------
# # 比较运算符：>、<、==、!=、>=、<=
# # 比较的结果永远是布尔值 True 或 False
# # 注意：= 是赋值，== 才是比较是否相等
# # ---------------------------------------------------------
# a = 10
# b = 20

# print("a > b :", a > b)    # False  大于
# print("a < b :", a < b)    # True   小于
# print("a == b:", a == b)   # False  等于
# print("a != b:", a != b)   # True   不等于
# print("a >= b:", a >= b)   # False  大于等于
# print("a <= b:", a <= b)   # True   小于等于

# print(f"a<b的结果是{a<b}") #True
# print("a<b的结果是%s"%(a<b))

# # 比较运算符也可以直接比较字面量
# print(5 >= 5)    # True
# print(3 == 3.0)  # True（int 和 float 值相等即相等）
# print("abc" == "abc")  # True（字符串也可以比较）
# print("abc" != "abd")  # True

# # 链式比较：Python 特有写法
# score = 85
# print(80 <= score < 90)  # True，等价于 80 <= score and score < 90

#if判断语句,
# Python 中常见的逻辑运算符（关键字）：
# - and — 逻辑与
# - or — 逻辑或
# - not — 逻辑非

# age=input("请输入你的年龄 ")
# # print(f"我现在已经{age}岁了")
# age=int(age)
# # if  18<=age<=22:  # 18<=age<=22 等价于 age>=18 and age<=22
# #     print("我已经成年了")
# # elif age>22:
# #     print("我已经大学毕业了")
# # else:
# #     print("我还没成年")


# #判断语句的嵌套
# has_ticket = True
# if age >= 18:
#     print("已成年")
#     if has_ticket:
#         print("有票，可以入场")
#     else:
#         print("没有票，不能入场")
# else:
#     print("未成年，禁止入场")

# score = int(input("请输入你的成绩："))
# if score >= 60:
#     print("及格")
#     if score >= 90:
#         print("优秀")
#     elif score >= 80:
#         print("良好")
#     else:
#         print("一般")
# else:
#     print("不及格")


#while循环的基础语法
# i=0
# while i<10:
#     print("我爱你")
#     i+=1

# #for循环的基础语法

# name="hello"
# for x in name:
#     print(x)

# name="itheima is a brand of itcast"
# sum=0
# for  i in name:
#     if(i=="a"):
#         sum+=1
# print(sum)

# ---------------------------------------------------------
# range 的语法
# ---------------------------------------------------------
# range(start, stop, step)
#   start：起始值，可以省略，默认是 0
#   stop：结束值，必须写，注意：不包含 stop 本身
#   step：步长，可以省略，默认是 1，也可以是负数（从大到小）
#
# 常见用法：
# range(5)          -> 0, 1, 2, 3, 4
# range(1, 5)       -> 1, 2, 3, 4
# range(1, 10, 2)   -> 1, 3, 5, 7, 9
# range(10, 0, -1)  -> 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
# range(10, 0, -2)  -> 10, 8, 6, 4, 2
#
# 注意：
# 1. range 生成的是可迭代对象，不是列表，需要 list(range(...)) 才能看到所有数字
# 2. range 常与 for 循环搭配使用：for i in range(10):
# 3. start < stop 时 step 必须为正；start > stop 时 step 必须为负，否则得到空序列

# for i in range(10):
#     print("哇爱你")


# #判断偶数
# num=input("请输入要判断的范围")
# num=int(num)
# sum=0
# for i in range(1,num):
#     if(i%2==0):
#         sum+=1
# print(sum)

#continue和break
for i in range(1,6):
    if(i==3):
        continue
    print(i)

# ---------------------------------------------------------
# continue：跳过本次循环，直接进入下一次循环
# 需求：打印 1~5，但跳过 3
# ---------------------------------------------------------
for i in range(1, 6):
    if i == 3:
        continue  # i 等于 3 时跳过后面的 print，直接进入下一次循环
    print(i)
# 输出：1 2 4 5

# continue 在 while 中的使用（注意先改变条件，否则可能死循环）
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue  # 跳过 3
    print(i)
# 输出：1 2 4 5

# ---------------------------------------------------------
# break：直接结束整个循环，循环体后面的代码不再执行
# 需求：打印 1~5，遇到 3 就停止
# ---------------------------------------------------------
for i in range(1, 6):
    if i == 3:
        break  # i 等于 3 时直接退出整个循环
    print(i)
# 输出：1 2

# break 在 while 中的使用
i = 0
while i < 100:
    i += 1
    if i == 4:
        break  # 循环到 4 就提前结束
    print(i)
# 输出：1 2 3

# ---------------------------------------------------------
# 对比小结：
# continue：只跳过当前这一次，循环还会继续
# break：整个循环立即结束，后面的次数都不再执行
#continue和break在嵌套循环中，只能作用于所在的循环上，无法对上层循环起作用
# ---------------------------------------------------------


