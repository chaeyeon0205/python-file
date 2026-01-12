#파일 입출력

import random
import os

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
print(lines)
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

# -------------------
# 4) 업앤다운 게임 시작
# -------------------
answer = random.randint(1, 2)
tries = 0

print("업앤다운 게임 시작! (1~100)")
while True:
    guess = input("숫자 입력: ")

    if guess.isdigit() == False:
        print("숫자만 입력해 주세요.")
        continue        #while문을 넘어가지 않은채 아래를 작동시키지 않고 while문 처음으로 돌아감

    guess = int(guess)
    tries += 1

    if guess < answer:
        print("UP")
    elif guess > answer:
        print("DOWN")
    else:
        print(f"정답! {tries}번 만에 맞췄습니다.")
        break

# 5) 닉네임 입력 받고 랭킹에 추가
name = input("닉네임을 입력하세요: ").strip()   #strip으로 공백 제거
if name == "":  #enter눌러서 넘어갔다면..
    name = "익명"

ranking.append([tries, name])

# 6) txt 파일에도 즉시 저장(한 줄 추가)
f = open(filename, "a", encoding="utf-8")   #"a"는 쓰기 전용(뒤에 추가), 파일없으면 생성, 기존 내용 유지
f.write(f"{tries},{name}\n")
f.close()

# 7) 정렬 후 TOP5 출력
ranking.sort()

print("\n===== 최신 랭킹 TOP 5 =====")      #메모장, 리스트 모두 갱신이 된 상태
top = ranking[:5]
for i in range(len(top)):
    print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
print("==========================")

""" 
✅ (1) line = "3,철수\n"
line 값
처음: "3,철수\n"
line = line.strip()
결과: "3,철수"
\n(줄바꿈) 제거됨
if line == "": continue
"3,철수"는 빈 문자열이 아님 → 통과
parts = line.split(",")
결과: ["3", "철수"]
if len(parts) != 2: continue
len(parts) = 2 → 통과
tries_str = parts[0].strip()
"3"
name = parts[1].strip()
"철수"
if tries_str.isdigit():
"3".isdigit() → True
tries = int(tries_str)
tries = 3
ranking.append([tries, name])
ranking에 [3, "철수"] 추가
📌 결과: ranking = [[3, "철수"]]

✅ (2) line = "\n" (빈 줄)
처음: "\n"
strip() 후: "" (완전 빈 문자열)
if line == "": continue 실행됨
📌 continue 때문에 아래 코드는 전부 건너뛰고 다음 줄로 넘어감
(즉, split도 안 하고 ranking에도 추가 안 함)

✅ (3) line = "5, 영희\n"
처음: "5, 영희\n"
strip() 후: "5, 영희"
빈 줄 아니므로 통과
split(",") → ["5", " 영희"]
길이 2 통과
tries_str = "5"
name = "영희" (앞 공백 strip으로 제거)
"5".isdigit() → True
tries = 5
ranking.append([5, "영희"])
📌 결과: ranking = [[3, "철수"], [5, "영희"]] """



######################################

#continue 와 break
while True:
    s = input("정수를 입력하면 확정됩니다: ")

    try:
        num = int(s)
        break                 
    except:
        print("정수만 입력하세요!")
        continue

print("확정된 값:", num)


import random 
answer = random.randint(1,2)
while True:
    s = input("숫자 입력(종료 q): ")
    if s == "q":
        break                 # 게임 종료
    try:
        guess = int(s)
    except:
        print("숫자만 입력!")
        continue              # 잘못 입력 → 다시 입력
    # 여기부터는 정상 숫자만 들어온 상태
    if guess < answer:
        print("UP")
    elif guess > answer:
        print("DOWN")
    else:
        print("정답!")
        break                 # 정답이면 반복 끝(게임 끝)