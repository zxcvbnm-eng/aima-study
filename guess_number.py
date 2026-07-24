from random import randint
answer = randint(1, 100)
print(f"answer是:{answer}")
sum=1
while True:
    guess=input("请输入猜测的数字 ")
    guess=int(guess)
    if(guess>answer):
        print("太大")
        sum+=1
    elif(guess<answer):
        print("太小")
        sum+=1
    else:
        print(sum)
        break

