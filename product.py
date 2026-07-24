# 输入商品名称
# 输入单价和数量
# 计算总价
# 保留两位小数输出
input("请输入商品名称 ")
price=input("请输入单价 ")
amout=input("请输入数量 ")
price=float(price)
amout=float(amout)

sum=price*amout
print(f"总价为{sum:.2f}")