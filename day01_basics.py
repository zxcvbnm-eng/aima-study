# 建立 day01_basics.py，至少练习：
# int、float、str、bool
# type()
# input()
# int()、float()、str()
# + - * / // % **
# 字符串拼接
# f-string
# 保留两位小数：{value:.2f}
# 特别记住：input() 得到的永远是字符串，进行数学计算前通常需要转换。


# 字面量：被写在代码中固定的量
# ---------------------------------------------------------
# 常见字面量类型总结：
# int(整数)：如 10、-5，支持 0b 二进制、0o 八进制、0x 十六进制，不可变，精度无上限
# float(浮点数)：如 3.14、1e-3，双精度，存在精度误差
# str(字符串)：如 'abc'、"abc"、'''多行'''，不可变，单/双/三引号均可
# bool(布尔)：True、False，是 int 的子类，值为 1 和 0
# list(列表)：如 [1, 2, 3]，可变、有序、允许重复
# tuple(元组)：如 (1, 2)，不可变、有序
# dict(字典)：如 {'a': 1}，可变，键唯一且须可哈希
# set(集合)：如 {1, 2, 3}，可变、无序、元素不重复
# 核心区别：可变性(list/dict/set 可变，其余不可变)；有序性(序列类有序，set 无序)



#变量
money=1000
print("钱包还有{}元".format(money))

money-=10
print("钱包还有{}元".format(money))

print(type(money))  # <class 'int'>     
print(type(3.14))  # <class 'float'>
print(type("hello"))  # <class 'str'>
print(type(True))  # <class 'bool'>
#变量无类型，变量存储的数据有类型

#数据类型转换
# int()、float()、str()
a=10
b=3.14
print(int(b))  # 3
print(float(a))  # 10.0
print(str(a))  # '10'   
print(type(str(a)))#  <class 'str'>

# ---------------------------------------------------------
# Python 常见运算符
# ---------------------------------------------------------
# 1. 算术运算符
#    +   加法        3 + 2      -> 5
#    -   减法        3 - 2      -> 1
#    *   乘法        3 * 2      -> 6
#    /   除法(结果一定是float)  7 / 2 -> 3.5
#    //  整除(向下取整)        7 // 2 -> 3，-7 // 2 -> -4
#    %   取余        7 % 2      -> 1
#    **  幂运算      2 ** 3     -> 8
#    注意：字符串也支持 + (拼接) 和 * (重复)，如 'ab' * 3 -> 'ababab'

print("3+2 =", 3+2)
print("3-2 =", 3-2)
print("3*2 =", 3*2)
print("7/2 =", 7/2)
print("7//2 =", 7//2)
print("7%2 =", 7%2)     
print("2**3 =", 2**3)
# 2. 赋值运算符
#    =   赋值        x = 10
#    复合赋值：+= -= *= /= //= %= **=
#    例：x += 1  等价于  x = x + 1

num = 10
print("num =", num)
num += 5  # 等价于 num = num + 5    
print("num =", num)

# ---------------------------------------------------------
# Python 标识符规范
# ---------------------------------------------------------
# 1. 命名规则（强制遵守，违反会报错 SyntaxError）：
#    - 只能由 字母（a-z、A-Z）、数字（0-9）、下划线（_）组成，Python 3 也支持中文，但不推荐
#    - 不能以数字开头，如 1name 是非法的
#    - 不能使用 Python 关键字，如 if、for、class、def、True、None 等
#      （可用 import keyword; print(keyword.kwlist) 查看所有关键字）
#    - 区分大小写：name、Name、NAME 是三个不同的标识符
#    - 不能使用特殊符号，如 -、空格、@、# 等
#

# ---------------------------------------------------------
# 字符串的三种定义方法
# ---------------------------------------------------------
# 1. 单引号：'内容'，适合内容中包含双引号的情况
# 2. 双引号："内容"，适合内容中包含单引号的情况
# 3. 三引号：'''内容''' 或 """内容"""，支持多行（换行），也可用作多行注释

str1 = '单引号定义：hello'
str2 = "双引号定义：it's OK"
str3 = '''三引号定义：
可以
跨多行'''

print(str1)
print(str2)
print(str3)
print(type(str1), type(str2), type(str3))  # 均为 <class 'str'>


#字符串的引用嵌套
name1 = '"Alice"'
name2="'Bob'"
name3="\"heo\""
print(name1, name2, name3)  # "Alice" 'Bob' "heo"

#拼接字符串
name="hello"
adress="汤臣一品"
print("我是"+name+"我的地址是"+adress)
#注意字符串无法和非字符串类型进行拼接

phone=18019869394
#字符串格式化
print("我是%s,我的地址是%s, 我的电话是%s"%(name,adress,phone))

# %s将内容转化成字符串，放入占位位置
# %d将内容转化成整数，放入占位位置
# %f将内容转化成浮点数，放入占位位置
#    %.2f 保留两位小数，四舍五入
# %5f,表示将浮点数的宽度设置为5
name = "Alice"
age = 20
pi = 3.14159
print("姓名:%s, 年龄:%d, 圆周率:%5.2f" % (name, age, pi))


# 2) f-string
score = 95.456
print(f"姓名:{name},明年：{age}")
print(f"姓名:{name}, 明年 {age + 1} 岁, 成绩:{score:.1f}")

#掌握input语句（函数）的使用

print("请告诉我你是谁")
name=input()
print(f"我是{name}")

phone=input("请告诉我你的号码 ")
phone=int(phone)
print(f"我的号码是{phone}",type(phone))
#input() 得到的永远是字符串，进行数学计算前通常需要转换。