# 사용자가 입력을 하면 입력한 값과 랜덤으로 나온 값과 비교해서
# 승/패를 만듭니다.
# 1. 게임시작
#    1. 3판 2 선승제
#    2. 단일 게임
#심화 3. 묵찌빠
# 2. 게임종료
def print_result(user,com, result):
    print(f"컴퓨터 : {com}  vs 나 : {user}\n")
    if result == 0:
        print("이겼다!\n")
    elif result == 1:
        print("졌다!\n")
    else:
        print("비겼다!\n")
    

def same_or_not(a,user):
    if a == user:
        return 2
    else:
        return 1

def try_rsp(a, user):
    for i in range(3):
        if user == c[i]:
            if a == c[i-1]:
                return 0
            else:
                return 1

def ask_again():
    while True:
        try:
            again = int(input("다시 도전하시겠습니까? 1) 예  2) 아니오 : "))
            if again == 1:
                print("게임을 다시 시작합니다. \n")
                return 1
            else:
                print("게임을 종료합니다.\n")
                return 0
        except ValueError:
            print("숫자를 입력하세요.")

def ask_input():
    while True:
        try:
            user = input("\n'가위 / 바위 / 보' 중에 하나를 입력해 주세요. : ")
            if user in c:
                return user
            else:
                print("잘못된 값입니다. 다시 입력해주세요.")
        except ValueError:
            print("입력오류! 다시 입력해주세요.")  

def single():
    again = 1
    while again == 1:
        a = random.choice(c)
        user = ask_input()  
        ask_same = same_or_not(a,user)   
        if ask_same == 1:
            result = try_rsp(a,user)
            print_result(user,a,result)
            again = ask_again()
        else:
            print_result(user,a,ask_same)
            again = ask_again()
        
def three_two():
    again=1
    score = [0,0,0]
    while again == 1:
        a = random.choice(c)
        user = ask_input()
        ask_same = same_or_not(a,user)  
        if ask_same == 1:
            result = try_rsp(a,user)
            print_result(user,a,result)
            if result == 0:
                score[0] += 1
            else:
                score[1] += 1
        else:
            print_result(user,a,ask_same)
            score[2] += 1
        print(f"SCORE: {score[0]}승 {score[1]}패 {score[2]}무")
        if score[0]==2:
            print("게임에서 이겼어요!\n")
            score = [0,0,0]
            again = ask_again()
        elif score[1]==2:
            print("게임에서 졌어요ㅠㅠ\n")
            score = [0,0,0]
            again = ask_again()
        elif score[2]==2:
            print("무승부로 게임이 끝났어요:)\n")
            score = [0,0,0]
            again = ask_again()


def RSP():
    result = 0
    again = 0
    while again ==0:
        a = random.choice(c)
        user = input("\n'가위 / 바위 / 보' 중에 하나를 입력해 주세요. : ")
        if user != a:
            result = try_rsp(a, user)
            if result == 0:
                print("나의 공격기회!\n컴퓨터와 같은 것을 내면 이겨요!\n")
                a2 = random.choice(c)
                user2 = input("\n'가위 / 바위 / 보' 중에 하나를 입력해 주세요. : ")
                result = same_or_not(a2,user2)
                if result == 0:
                    print("축하합니다! 묵찌빠에서 이겼어요!\n")
                elif result == 1:
                    print("아쉬워요...다시 도전해보세요!\n")
                again = ask_again()

            elif result == 1:
                print("컴퓨터의 공격기회. 방어해보세요!\n컴퓨터와 다른 것을 내면 방어할 수 있어요!\n")
                a2 = random.choice(c)
                user2 = input("\n'가위 / 바위 / 보' 중에 하나를 입력해 주세요. : ")
                result= same_or_not(a2,user2)
                if result == 0:
                    print("게임에서 졌어요.. 다시 도전해보세요!\n")                    
                elif result == 1:
                    print("방어 완료!\n")
                again = ask_again()

        elif user == a:
            print(f"컴퓨터 : {a}  vs 나 : {user}  \n비겼다!\n다시 시도해보세요.")

        else:
            print("다시 입력해주세요.\n")

import random
c = ["가위", "바위", "보"]
a = random.choice(c)

while True:
    n = int(input("게임을 시작하시겠습니까? 1) 예 2) 아니오 : "))
    if n == 1:
        again = 1
        while again == 1:
            what_game = int(input("\n게임을 선택해주세요.  1) 단일게임  2) 3판 2선승제  3) 묵찌빠 : "))
            if what_game == 1:
                single()
                
            elif what_game == 2:                
                three_two()

            elif what_game == 3:
                RSP()

            else:
                print("게임을 종료합니다.")
                break
            again = int(input("게임을 계속하시겠습니까?(Menu로 돌아가기) 1) 예  2) 아니오 : "))
    print("게임을 완전히 종료합니다. ")
    break