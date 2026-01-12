import random 
import os

def ready_rank():   #랭크 파일 준비 함수
    #파일 입출력
    ranking_level1 = []
    ranking_level2 = []
    ranking_level3 = []

    for level in range(1,4):
        if level == 1:
            filename = "ranking_level1.txt"
        elif level == 2:
            filename = "ranking_level2.txt"
        else:
            filename = "ranking_level3.txt"

        # 1) 파일 없으면 생성
        if not os.path.exists(filename):    #파일이 존재하지 않는다면 작동 -> 존재하는데 작동하면 "w"로 인해 내용이 삭제되니까
            f = open(filename, "w", encoding="utf-8")   #"w" 는 쓰기전용, 파일없으면 새로 생성, 파일있으면 내용 전부 삭제 후 새로 씀
            f.close()   #파일을 닫아줘야 파일 내용이 제대로 저장되고 다른 문제가 발생하지 않을수 있음

        # 2) 파일에서 랭킹 불러오기 -> [[tries, name], [tries, name], ...]
        f = open(filename, "r", encoding="utf-8")       #"r" 은 읽기전용, 파일이 없으면 에러
        lines = f.readlines()   #한줄씩
        f.close()

        for line in lines:
            line = line.strip()  # 줄 끝 개행(줄바꿈) 제거 -> 입력될때 \n가 기본적으로 들어가있었기 때문
            if line == "":      # 비어있는 줄 처리
                continue

            parts = line.split(",")   # "3,철수" -> ["3", "철수"]
            if len(parts) != 2: # 비어있는 값 처리
                continue

            tries_str = parts[0].strip()
            name = parts[1].strip()    # " 영희"처럼 앞에 공백있는 것을 strip으로 제거

            # tries가 숫자인지 간단히 확인
            if tries_str.isdigit(): #isdigit은 문자열의 모든 문자가 숫자일때 True 하나라도 숫자가 아니면 False (실수x음수x)
                tries = int(tries_str)
                if level == 1:
                    ranking_level1.append([tries, name])
                elif level == 2:
                    ranking_level2.append([tries, name])
                else:
                    ranking_level3.append([tries, name])
    return ranking_level1 , ranking_level2, ranking_level3
    

def int_input(title):      # 0 이상의 정수를 받는 함수. 입력오류처리용
    while True:            # 입력값이 올바를 때까지 계속 입력받음
        user = input(f"\n{title}")
        if user.isdigit() == False :
            print("다시 입력해주세요.")
            continue 
        return int(user)
            

def how_hard(level, level_x):  # 관리자 모드에서 레벨 변경 시(level_x) game()함수의 각 난이도의 값이 변경된다.
    if level == 1:
        return 50*level_x      # level_x의 초기 값은 1, 레벨 변경 시 자연수 입력됨
    elif level ==2:
        return 100*level_x
    elif level ==3:
        return 500*level_x

def game(level_x ,nums1, nums2, nums3):   # 업앤다운 게임의 실질적인 부분            -> 여기랑 메인 수정 필요!!
    while True:          # 게임시작
        title = "난이도를 선택해주세요. 1) 쉬움 2) 보통 3) 어려움 : "
        level = int_input(title)
        if  level >3 :   # input에서 거르지 못한 값 제외
            print("레벨을 잘못 선택했습니다.")
            continue        
        b = how_hard(level, level_x)  # 초기 값: level 1 = 50 / level 2 = 100 /level 3 = 500
        correct = random.randint(1,b)
        tryi = 0      # 시도횟수 정의 & 초기화
        while True:   # 정답을 맞출때까지 값을 입력받는 부분
            tryi += 1 # 한 번 값을 넣을 때마다 (실행될 때마다) 시도횟수 적립
            n_title = f"1~{b}의 정수값을 입력해주세요. : "      # 난이도 변화에 따라 달라지는 변수 & 입력값 제목
            n = int_input(n_title)      # 추측값 입력함수
            if n < correct :
                print("더 높은 값을 입력해주세요. \n")
                hint(correct)           # 힌트 제시
            elif correct < n  and n <= b :
                print("더 낮은 값을 입력해주세요. \n")
                hint(correct)           # 힌트 제시
            elif n == correct:
                print(f"정답입니다! 답은 {correct}이였고, 시도횟수는 {tryi}번입니다.\n")
                name = input("이름을 입력해주세요: ")   # 랭킹 저장을 위한 이름 입력
                if level == 1:
                    nums1.append([tryi, name])       # 랭킹 저장
                    nums1.sort()
                elif level == 2:
                    nums2.append([tryi, name])       # 랭킹 저장
                    nums2.sort()
                elif level == 3:
                    nums3.append([tryi, name])       # 랭킹 저장
                    nums2.sort()
                ask_again = "다시 도전하시겠습니까? 1)예 2)아니오 : "
                again = int_input(ask_again)            # 입력 오류 처리, 1 or 2 외에 다른 값을 넣으면 메뉴로 돌아감
                if again == 1:
                    print("게임을 다시 시작합니다. \n")
                else:
                    print("게임 종료. 메뉴로 돌아갑니다. \n")

                    break
            else:
                print(f"1에서 {b} 사이의 정수값이 아닙니다.")

def see_rank(nums1, nums2, nums3):  # Menu 2. 랭킹보기 / 저장해놓은 랭킹 리스트 받음.
    for level in range(1,4):    # level 1~3 보기 위한 반복문
        print(f"\nLevel {level} 명예의 전당 (5위까지 출력)")
        if level == 1:
            new_nums = nums1[:5]        # 5위 이상 입력된 리스트 정리를 위한 리스트 재할당(리스트가 비어있어도 오류가 안남)
        elif level == 2:
            new_nums = nums2[:5]
        elif level == 3:
            new_nums = nums3[:5]
        for r in range(len(new_nums)):  # 비어있는 리스트로 인한 오류 처리
            print(f"{r+1}위 {new_nums[r][1]} {new_nums[r][0]}회")   # 이름과 시도횟수 출력

""" 
    # 3) 기존 TOP5 출력
        ranking.sort()  # tries(시도횟수) 기준 오름차순 정렬 (리스트 첫 값 기준)
        print("\n===== 기존 랭킹 TOP 5 =====")
        if len(ranking) == 0:
            print("아직 랭킹 기록이 없습니다.")
        else:
            top = ranking[:5]
            for i in range(len(top)):
                print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")  # 0 1 2 3 4
        print("==========================\n")
    """     

def hint(correct):          # 게임이 진행되고 있을때 힌트 선택 기능
    ask_title = "힌트가 필요하신가요? 1) 예 2) 아니오 : "
    ask_hint = int_input(ask_title)     # 힌트 선택 시 오류 처리
    while ask_hint == 1:    # 힌트가 필요하다고 답했을 때만 진행 & 다른 정수 선택 시 재질문 
        title = "어떤 힌트를 선택하시겠습니까? 1) 짝수/홀수 힌트  2) 10단위 힌트 : "
        what_hint = int_input(title)    # 힌트 선택 시 오류 처리
        if what_hint == 1:  # 짝수/홀수 힌트
            if correct % 2 == 0:
                print("정답은 짝수입니다.\n")
            else:
                print("정답은 홀수입니다.\n")
            break
        elif what_hint ==2: # 10단위 힌트
            a = (correct % 100) //10    # 10 단위 숫자 추출
            print(f"정답의 10의 단위 숫자는 {a}입니다.\n")
            break

def exp():      # Menu 3. 도움말
    print("1. 게임 설명\n"
        "   1) 난이도를 선택합니다.\n" \
        "   2) 난이도에 따라 주어진 범위 내의 랜덤값을 맞추는 번호를 입력합니다.\n" \
        "   3) 정답을 맞출 때까지 계속 진행합니다.\n" \
        "2. 랭킹 설명\n" \
        "   1) 각 게임 난이도마다 정답을 맞춘 시도횟수가 적을 수록 높은 랭킹을 차지합니다.\n" \
        "3. 관리자 모드 설명\n" \
        "   1) 랭킹을 초기화 할 수 있습니다.\n" \
        "   2) 랭킹을 초기화 한 후 게임 난이도를 더 어렵게 조정할 수 있습니다.(맞추는 숫자의 범위를 늘려서 조정)")
    
def rank_clear(nums1, nums2, nums3):        # 랭킹 초기화 - Menu 4. 관리자 모드의 1)랭킹 초기화, 2)난이도 조정에서 적용됨
    nums1.clear()
    nums2.clear()
    nums3.clear()
        
def manager_mode(level_x, nums1, nums2, nums3):         # Menu 4. 관리자 모드
    ask_choose = "\n어떤 기능을 변경하시겠습니까?\n 1) 랭킹 초기화 2) 난이도 조정 3) 변경하지 않음 : "
    choose = int_input(ask_choose)          # 입력값 오류 처리
    if choose == 1:         # 랭킹 초기화
        rank_clear(nums1, nums2, nums3)
        return level_x      # main 함수에서 manarger_mode 함수의 리턴 값을 level_x라는 변수에 재할당 하기 때문에 오류처리를 위해 입력함
    elif choose == 2:       # 난이도 조정
        rank_clear(nums1, nums2, nums3)         
        ask_level = "\n초기 설정의 몇 배 어렵게 조정할까요? (1 이상의 정수로 설정해주세요.) : "
        level_x = int_input(ask_level)  # 오류 처리된 자연수 입력값을 새로운 레벨로 받기
        print(f"\n초기 설정 난이도의 {level_x}배로 설정되었습니다. \n")
        return level_x      # 바뀐 난이도를 내보내 main 함수에서 level_x 변수에 재할당

def main():        # 실제로 돌리게 되는 메인 코드
    nums1, nums2, nums3 = ready_rank()
    nums1 = []     # 게임 레벨 별 랭킹 저장할 리스트 정의
    nums2 = []
    nums3 = []
    level_x = 1    #초기 레벨 정의(배수 : 1) -> 관리자 모드를 통해 조정 가능
    while True:
        menu = "\nMENU = 1) 게임 시작 2) 랭킹 보기 3) 도움말 4)관리자 모드 5) 게임종료 : "
        x = int_input(menu)     # 입력 오류 처리. 정수 입력 값 받기
        if x == 1:      # 게임 진행
            again =1
            while again == 1:   # 게임이 끝나도 다시 물어보고 다시 도전하겠다고 하면(1 입력) 계속 진행.
                print("\n게임을 시작하겠습니다.")                
                game(level_x ,nums1, nums2, nums3)      # 게임 진행

        elif x == 2:    # 랭킹 보기
            see_rank(nums1, nums2, nums3)            
        elif x == 3:    # 도움말 보기
            exp()
        elif x == 4:    # 관리자 모드
            level_x = manager_mode(level_x, nums1, nums2, nums3)
            
        elif x == 5:    # 게임 종료
            print("게임을 완전히 종료합니다.")
            break 
        else:           # 잘못된 메뉴 선택시 
            print("다시 선택해주세요. \n")

main()  #게임 실행