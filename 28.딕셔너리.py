#리스트 1차원 2차원
#딕셔너리
person = {"name1" : "송채연", "age": 26, "s": [1,2,3]}
print(person)
print(person["name1"])    #키를 호출하면 변수가 나옴. 결과 : 송채연
print(type(person["s"]))  #list도 넣고, 출력가능

student = {"name": "송채연", "age" : 26, "grade": 3}
print("이름 : ", student["name"])

person["name1"] = "홍길동"  #[]안의 키가 있으면 값이 바뀌는거고
person["이름"] = "홍길동"    #[]안의 키가 없으면 값이 추가가 됨
person["age"] = 21
print(person)

for k in person:
    print(k)          #key
    print(person[k])  #value

# 여러학생 정보 관리
students = [
    {"name":"민수", "score" : 80},
    {"name":"성민", "score" : 60},
    {"name":"은혁", "score" : 70}
]
for s in students:
    print(s["name"], s["score"])  #리스트 반복문

total = 0
for s in students: 
    total += s["score"]
print("평균 점수 : ",  total/len(students))

student = {"name": "송채연", "age" : 26, "grade": 3}
if student["grade"] >= 3:
    student["result"] = "우수 학생"
else:
    student["result"] = "보통 학생"
print(student)

#keys / values / items 자주 사용
person = {"name1" : "송채연", "age": 26, "s": [1,2,3]}
print(person.keys())
print(person.values())
print(person.items())

for k, v in person.items():
    print(k,v)

#딕셔너리 메서드
#값 가져오기
print(person.get("age"))
print(person.get("name1"))
print(person)

#값 추가/갱신
print(person.update({"age":22, "city":"seoul"})) #추가, 갱신 한번에 가능
print(person)

#값 삭제1 - 휴지통
a = person.pop("s")       # a = [1,2,3]처럼 값이 할당됨
print(a)
print(person)

#값 삭제2 - 완전삭제
del person["name1"]
print(person)

#마지막 요소 삭제 = popitem()
k, v = person.popitem()
print(k,v)
print(person)

#전체 삭제 clear()
#person.clear()
print(person)
print(len(person))  #정수로 반환

#포함 여부 (키 기준) in
print("name1" in person)  #True or False 로 반환
print("age" in person)