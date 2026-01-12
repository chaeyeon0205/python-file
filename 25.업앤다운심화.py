#1. 관리자모드 기능 1개 ex.랭킹 초기화/ 1개는 임의 기능 추가
#2. 도움말 -> 설명서
#3. 힌트 -> 십의 자리(반환) 반복횟수 3번/5번 -> 십의 자리/기능 추가

import random 
nums1 = []
nums2 = []
nums3 = []
level_x = 1
while True:
    x = int(input("\nMENU = 1) 게임 시작 2) 랭킹 보기 3) 도움말 4)관리자 모드 5) 게임종료 : "))
    if x == 1:
        again =1
        while again == 1:
            print("\n게임을 시작하겠습니다.")
            level = int(input("난이도를 선택해주세요. 1) 쉬움 2) 보통 3) 어려움 : "))
            tryi = 0
            if level == 1:
                b = 50*level_x
            elif level ==2:
                b = 100*level_x
            elif level ==3:
                b = 500*level_x
            else:
                print("게임을 종료합니다.")
                break
            corret = random.randint(1,b)
            while True:
                tryi += 1
                n = int(input(f"1~{b}의 정수값을 입력해주세요. : "))            
                if n < corret :
                    print("더 높은 값을 입력해주세요. \n")
                elif corret < n  and n <= b :
                    print("더 낮은 값을 입력해주세요. \n")
                elif n == corret:
                    print(f"정답입니다! 답은 {corret}이였고, 시도횟수는 {tryi}번입니다.\n")
                    name = input("이름을 입력해주세요: ")
                    if level == 1:
                        nums1.append([tryi, name])
                    elif level == 2:
                        nums2.append([tryi, name])
                    elif level == 3:
                        nums3.append([tryi, name])
                    break
                else:
                    print(f"1에서 {b} 사이의 정수값이 아닙니다.")
            again = int(input("다시 도전하시겠습니까? 1)예 2)아니오 : "))
            if again == 1:
                print("게임을 다시 시작합니다. \n")
            elif again == 2:
                break
    elif x == 2:
        nums1.sort(reverse=False)
        nums2.sort(reverse=False)
        nums3.sort(reverse=False)
        for i in range(1,4):
            print(f"\nLevel {i} 명예의 전당 (5위까지 출력)")
            level = i
            if level == 1:
                new_nums = nums1[:5]
            elif level == 2:
                new_nums = nums2[:5]
            elif level == 3:
                new_nums = nums3[:5]
            for r in range(len(new_nums)):
                print(f"{r+1}위 {new_nums[r][1]} {new_nums[r][0]}회") 
    elif x == 3:
        print("1. 게임 설명\n"
              "   1) 난이도를 선택합니다.\n" \
              "   2) 난이도에 따라 주어진 범위 내의 랜덤값을 맞추는 번호를 입력합니다.\n" \
              "   3) 정답을 맞출 때까지 계속 진행합니다.\n" \
              "2. 랭킹 설명\n" \
              "   1) 각 게임 난이도마다 정답을 맞춘 시도횟수가 적을 수록 높은 랭킹을 차지합니다.\n" \
              "3. 관리자 모드 설명\n" \
              "   1) 랭킹을 초기화 할 수 있습니다.\n" \
              "   2) 랭킹을 초기화 한 후 게임 난이도를 더 어렵게 조정할 수 있습니다.(맞추는 숫자의 범위를 늘려서 조정)")
    elif x == 4:
        while True:
            choose = int(input("\n어떤 기능을 변경하시겠습니까?\n 1) 랭킹 초기화 2) 난이도 조정 3) 변경하지 않음 : "))
            if choose == 1:
                nums1.clear()
                nums2.clear()
                nums3.clear()
            elif choose == 2:
                nums1.clear()
                nums2.clear()
                nums3.clear()
                level_x = int(input("\n초기 설정의 몇 배 어렵게 조정할까요? (1 이상의 정수로 설정해주세요.) : "))
                print(f"\n초기 설정 난이도의 {level_x}배로 설정되었습니다. \n")
            break
    
    elif x == 5:
        print("게임을 완전히 종료합니다.")
        break 
    else:
        print("다시 선택해주세요. \n")