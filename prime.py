# 输入一个整数
# 判断它是不是质数
# 使用 for + range + if + break
# 小于2的数字都不是质数
answer=input("请输入一个整数 ")
answer=int(answer)
if answer<2:
    print("不是质数")
elif answer==2:
    print("是质数")
#for...else 的规则：
# 循环正常跑完（没被 break 打断）就执行 else；一旦 break 就跳过 else。要注意
else :
    for i in range(2,answer):
        if(answer%i==0):
            print("不是质数")
            break
    else:
        print("是质数")
    
    
