# 要求：
# 输入姓名
# 输入体重，单位千克
# 输入身高，单位米
# 计算 BMI
# 用 f-string 输出完整结果，保留两位小数
# 公式：
# BMI = 体重 ÷ 身高²

# name=input("请输入你的姓名 ")
# mg=input("请输入你的体重 ")
# mh=input("请输入你的身高 ")
# mg=int(mg)
# mh=float(mh)
# bmi=mg/mh**2
# print(f"姓名{name},体重{mg},身高{mh},BMI{bmi:.2f}")

# pi=3.1415926
# print("圆周率为%.2f" % pi)      # 直接传变量
# print(f"圆周率为{pi:.2f}")      # f-string（推荐）
# 修改第一天的 BMI 程序，增加判断：
# BMI < 18.5：偏瘦
# 18.5～23.9：正常
# 24～27.9：偏胖
# BMI >= 28：肥胖

# if bmi<18.5:
#     print("偏瘦")
# elif bmi>=18.5 and bmi<=23.9:
#     print("正常")
# elif bmi>=24 and bmi<=27.9:
#     print("偏胖")
# else:
#     print("肥胖")

# 使用 for 计算1～100的总和。
# sum=0
# for i in range(1,101):
#     sum+=i;
# print(sum)

# 使用 while 计算1～100中所有偶数之和。
sum=0
i=1
while i<=100:
    if(i%2==0):
        sum+=i
    i+=1
print(sum)


