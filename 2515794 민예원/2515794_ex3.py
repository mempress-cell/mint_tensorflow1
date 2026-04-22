#가위 바위 보 게임하기

import random

win=0

while win<2:
    print("당신의 선택은 무엇입니까? (1.가위, 2.바위, 3.보): ",end=' ')
    user_input=input()
    if not user_input.isdigit():
        print("잘못선택했습니다. 다시 선택하세요.")
        continue
    user=int(user_input)
    if user not in [1,2,3]:
        print("잘못선택했습니다. 다시 선택하세요.")
        continue
    com=random.randint(1,3)
    choices={1:"가위",2:"바위",3:"보"}
    print(f"당신은 {choices[user]}를 냈습니다. 알파고는 {choices[com]}를 냈습니다.")

    if user==com:
        print("비겼습니다")
    elif (user==1 and com==3)or(user==2 and com==1)or(user==3 and com==2):
        win+=1
        print(f"당신이 이겼습니다. {win}승")
    else:
        print("알파고가 이겼습니다. 1승")
    print("="*30)

print("당신의 승리입니다. 종료합니다")
