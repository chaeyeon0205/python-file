#로또번호추출기

#lotto append
#중복 없이
#멤버쉽 연산자 in/ not in -> 포함여부확인
#[1,2,3,6,5,4] 6개가 출력되었다... -> 정렬
#1회 2회 3회...
#int로
#1회 : 1 2 3 4 5 6
#2회 : 4 6 8 9 10 14
import random
history = []
while True:
    menu = int(input("메뉴 1)추첨 2) 이력 보기 3) 종료 : "))
    print()
    if menu == 1:
        lotto = []
        while len(lotto) <= 6:
            a = random.randint(1,45)
            if a not in lotto:
                lotto.append(a)
                lotto.sort(reverse=False)
        print("추천 로또번호 : ", end = "")
        for i in range(6):
            print(lotto[i], end = " ")
        print("\n")
        history.append(lotto)
    elif menu == 2:
        print("추천된 이력")
        for i in range(len(history)):
            print(f"{i+1}회 : ", end = "")
            for s in range(6):
                print(history[i][s], end = " ")
            print()
        
    elif menu == 3:
        print("프로그램이 종료됩니다.")
        break



""" 
#자동/수동 선택, 수동 선택시 반자동 입력가능 형태
import random
history = []
while True:
    menu = int(input("메뉴 1)추첨 2) 이력 보기 3) 종료 : "))
    print()
    if menu == 1:
        lotto = []       
        method = int(input("어떤 방식으로 진행하시겠습니까? 1)자동 2)수동 : "))

        while (method == 2) and (len(lotto) <= 6) :
            num = int(input("1부터 45까지의 정수 중 하나를 입력해주세요.: "))
            if (1 <= num <= 45) and (num not in lotto):
                lotto.append(num)
                lotto.sort()
                method = int(input('계속 입력하시겠습니까? 1)예 2)아니오 ')) + 1
            else:
                print("1~45의 정수값이 아니거나 중복된 값입니다.")

        while len(lotto) <= 6:
            a = random.randint(1,45)
            if a not in lotto:
                lotto.append(a)
                lotto.sort(reverse=False)
        print(f"추천 로또번호 : {lotto[0]} {lotto[1]} {lotto[2]} {lotto[3]} {lotto[4]} {lotto[5]} \n")
        history.append(lotto)

    elif menu == 2:
        print("추천된 이력")
        for i in range(len(history)):
            print(f"{i+1}회 : {history[i][0]} {history[i][1]} {history[i][2]} {history[i][3]} {history[i][4]} {history[i][5]}")
        print()

    elif menu == 3:
        print("프로그램이 종료됩니다.")
        break """


