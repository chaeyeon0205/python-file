import random 
nums1 = []
nums2 = []
nums3 = []
while True:
    x = int(input("MENU = 1) 게임 시작 2) 랭킹 보기 3) 도움말 4)관리자 모드 5) 게임종료 : "))
    if x == 1:
        again =1
        while again == 1:
            print("게임을 시작하겠습니다.")
            level = int(input("난이도를 선택해주세요. 1) 쉬움 2) 보통 3) 어려움 : "))
            tryi = 0
            if level == 1:
                b = 50
            elif level ==2:
                b = 100
            elif level ==3:
                b = 500
            else:
                print()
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
            print(f"Level {i} 명예의 전당 (5위까지 출력)")
            level = i
            if level == 1:
                new_nums = nums1[:5]
            elif level == 2:
                new_nums = nums2[:5]
            elif level == 3:
                new_nums = nums3[:5]
            for r in range(len(new_nums)):
                print(f"{r+1}위 {new_nums[r][1]} {new_nums[r][0]}회")            
    elif x == 5:
        print("게임 종료")
        break 
    else:
        print("다시 선택해주세요. \n")