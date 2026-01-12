import random
import os

def ready_rank():   #랭킹 파일 준비 함수  -> 랭킹 기록 항목 변경 시 수정 필요/ return: ranking 리스트 
#파일 입출력
    filename = "ranking.txt"

    # 1) 파일 없으면 생성
    if not os.path.exists(filename):    #파일이 존재하지 않는다면 작동 -> 존재하는데 작동하면 "w"로 인해 내용이 삭제되니까
        f = open(filename, "w", encoding="utf-8")   #"w" 는 쓰기전용, 파일없으면 새로 생성, 파일있으면 내용 전부 삭제 후 새로 씀
        f.close()   #파일을 닫아줘야 파일 내용이 제대로 저장되고 다른 문제가 발생하지 않을수 있음

    # 2) 파일에서 랭킹 불러오기 -> [[tries, name], [tries, name], ...]
    ranking = []

    f = open(filename, "r", encoding="utf-8")       #"r" 은 읽기전용, 파일이 없으면 에러
    lines = f.readlines()   #한줄씩
    f.close()

    for line in lines:
        line = line.strip()  # 줄 끝 개행(줄바꿈) 제거 -> 입력될때 \n가 기본적으로 들어가있었기 때문
        if line == "":
            continue

        parts = line.split(",")   # ["3", "철수"]
        if len(parts) != 2:
            continue

        tries_str = parts[0].strip()
        name = parts[1].strip()

        # tries가 숫자인지 간단히 확인
        if tries_str.isdigit(): #isdigit은 문자열의 모든 문자가 숫자일때 True 하나라도 숫자가 아니면 False (실수x음수x)
            tries = int(tries_str)
            ranking.append([tries, name])
    return ranking


def print_rank(ranking):  # Menu 2. 랭킹보기 / 저장해놓은 랭킹 리스트 받음. (Top 5 출력)     -> ranking 입력 리스트 필요
    ranking.sort()  # tries(시도횟수) 기준 오름차순 정렬 (리스트 첫 값 기준)
    print("\n===== 기존 랭킹 TOP 5 =====")
    if len(ranking) == 0:
        print("아직 랭킹 기록이 없습니다.")
    else:
        top = ranking[:5]
        for i in range(len(top)):
            print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")  # 0 1 2 3 4
    print("==========================\n")


def int_input(title):      # 0 이상의 정수를 받는 함수. 입력오류처리용
    while True:            # 입력값이 올바를 때까지 계속 입력받음
        user = input(f"\n{title}")
        if user.isdigit() == False :
            print("다시 입력해주세요.")
            continue 
        return int(user)

def ready_category(category_name):
#파일 입출력
    filename =  f"{category_name}.txt"

    # 1) 파일 없으면 생성
    if not os.path.exists(filename):    #파일이 존재하지 않는다면 작동 -> 존재하는데 작동하면 "w"로 인해 내용이 삭제되니까
        f = open(filename, "w", encoding="utf-8")   #"w" 는 쓰기전용, 파일없으면 새로 생성, 파일있으면 내용 전부 삭제 후 새로 씀
        f.close()   #파일을 닫아줘야 파일 내용이 제대로 저장되고 다른 문제가 발생하지 않을수 있음

    # 2) 파일에서 랭킹 불러오기 -> [[name], [name], ...]
    category_name = []

    f = open(filename, "r", encoding="utf-8")       #"r" 은 읽기전용, 파일이 없으면 에러
    lines = f.readlines()   #한줄씩
    f.close()
    print(lines)
    for name in lines:
        name = name.strip()  # 줄 끝 개행(줄바꿈) 제거 -> 입력될때 \n가 기본적으로 들어가있었기 때문
        if name == "":
            continue
        # word가 문자인지 간단히 확인
        if name.isalpha(): # 문자열의 모든 문자가 문자일때 True 하나라도 숫자가 아니면 False (실수x음수x)
            name = str(name)
            category_name.append(name)
    return category_name
a = "banana"
x = []
for i in range(len(a)):
    x.append("_")
print(*x)

def game(fruits, animals, sports):
    #카테고리, 난이도 선택
    category = int_input(" 카테고리를 선택해 주세요.  1) 과일  2) 동물  3) 스포츠  : ") 
    if not (1<= category <= 3):
        print("잘못된 입력값입니다. 다시 입력해주세요.")   
    if category == 1:
        category = fruits
    elif category == 2:
        category = animals
    else:
        category = sports
    level = int_input("난이도를 선택해 주세요.  1) 쉬움  2) 보통  3) 어려움  : ")
    if not (1<= category <= 3):
        print("잘못된 입력값입니다. 다시 입력해주세요.")
    
    #레벨에 따라 정답값 추출하기
    num = [] 
    for i in range (1,4):
        if level == i:
            for a in category:
                if (((i-1)*3 +1) < len(a) <= ( i*3 +1)):
                    num.append(a)
    corret = random.choice(num)
    
    #초기 상태 출력
    x = []
    for i in range(len(corret)):
        x.append("_ ")
    print()
    print("목숨 : 15")
    
"""     
    chance = 15
    while True:
        user = input("알파벳 하나를 입력해주세요. : ")
        if len(user) != 1:
            continue
        if not user.isalpha():
            continue
        for i in range(len(corret)):
            if corret[i]== user:

 """




            

def main():        # 실제로 돌리게 되는 메인 코드
    ranking = ready_rank()
    fruits = ready_category("fruits")
    animals = ready_category("animals")
    sports = ready_category("sports")
    while True:
        menu = int_input("\nMENU = 1) 게임 시작 2) 랭킹 보기 3) 규칙보기(Help) 4)관리자 모드 5) 게임종료 : ") # 입력 오류 처리. 정수 입력 값 받기
        if menu == 1:      # 게임 진행
            again =1
            while again == 1:   # 게임이 끝나도 다시 물어보고 다시 도전하겠다고 하면(1 입력) 계속 진행.
                print("\n게임을 시작하겠습니다.") 

                game(fruits, animals, sports)      # 게임 진행

                again = int_input("다시 도전하시겠습니까? 1)예 2)아니오 : ")     # 입력 오류 처리, 1 or 2 외에 다른 값을 넣으면 메뉴로 돌아감
                if again == 1:
                    print("게임을 다시 시작합니다. \n")
                else:
                    print("게임 종료. 메뉴로 돌아갑니다. \n")
        elif menu == 2:    # 랭킹 보기
            print_rank(ranking)           
        elif menu == 3:    # 도움말 보기
            exp()
        elif menu == 4:    # 관리자 모드
            manager_mode()
            
        elif menu == 5:    # 게임 종료
            print("게임을 완전히 종료합니다.")
            break 
        else:           # 잘못된 메뉴 선택시 
            print("다시 선택해주세요. \n")

#main()  #게임 실행