# 셋 set
# 생성/출력 (중복 제거 + 순서 없음)
s = {10,20,20,30}
print(s)   #출력 값 : {10, 20, 30}

#값 추가
s.add(40)
print(s)

#여러 값 추가 - update()
s.update([10,20,30,50])
print(s)  # 중복 값 제외하고 없던 값은 추가됨

#값 삭제1 - remove()
#s.remove(99) #없는 값 지우려면 Error
s.remove(30) 
print(s)

#값 삭제 2 - discard()
s.discard(99)   #없으면 무시

#값 삭제3 - pop()  임의의 값 삭제 후 반환
x = s.pop()  # 어떤 값 나올지는 모름
print(x)
print(s)

#전체 삭제 - clear()
#s.clear()

#포함여부
print(20 in s)    #True or False -> set 사용하는게 제일 연산 빠름

names = ["민수","철수", "민수", "영희"]
uniqe = set(names)
print(uniqe)
# a = list ((10,20,30)) 도 가능

#집합 연산
a = {1,2,3}
b = {3,4,5}
print(a | b)    #합집합     or
print(a & b)    #교집합     and
print(a - b)    #차집합     not (왼쪽 기준)
print(a ^ b)    #대칭차집합  xor (합집합의 반대)

#비트 연산자와 논리연산자
print("" or "문자")     #앞이 비어있으면 뒤를 선택
print("문" or "문자")   #앞이 있으면 앞을 선택 - 뒤를 비교하지 않음
print(0 and 999)       #앞이 False면 앞을 반환
print(10 and 999)      #앞이 True면 뒤를 반환

print("" or "문자")    #문자에서 더하기는 오류..
print("문" or "문자")  
print(0 & 999)       
print(10 & 999) 

#좌석 배치 변경 전/후
before = {("A",1), ("A",2), ("B",1)}
after = {("A",1), ("B",1), ("B",2)}
print("공통 좌석 : ", before & after)
print("사라진 좌석 : ", before - after)
print("추가된 좌석 : ", after - before)
print("변경된 좌석 : ", before ^ after)