#사용자 정의 함수 def
def show_students():
    print("학생 목록 출력")
    print("kim - 90점")
    print("lee - 80점")

show_students()

#조건
# 1. 2번이상 반복이 된다.
# 2. while / if 구조자체가 반복이 된다.
# 3. 한 함수가 입력/처리/출력 -> 나누기
# 4. 한 번 고치면 여러 곳을 고쳐야 한다.

""" def 함수이름(매개변수):
    실행할 코드

함수이름(매개변수) """

def add(a,b):       #a b 는 매개변수
    return a + b    #연산을 하고, 가지고 있는다. -> 필요에 의해 반환(돌려준다.)
print(add(3,4))     # 3,4 -> 인자(인수)
print(add(53,44))  

def s(a,b="안녕하세요"):       #매개변수를 고정시킬 수 있음
    print(b,a)

# 가변인자
def total(*args):      #인자의 개수가 정해지지 않음
    print(args)
total(1,2,3,4)  #튜플(변하지 않는) 형태로 출력 -  (1, 2, 3, 4)

def sum_all(*nums):    
    total = 0 
    for n in nums:
        total += n
    return total
print(sum_all(1,2,3,4,5))

#가변 딕셔너리
def show_info(**kwargs):
    print(kwargs)
show_info()

def show_info(**info):
    for k, v in info.items():
        print(k, ":", v)
show_info(name = "kim", score = [80,90], grade = "c")

def example(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)
example(1,2,3,4,name = "송채연")   #출력 결과: 1  /  (2, 3, 4)   /   {'name': '송채연'}

#전역변수 / 지역변수
x = 10  #전역
def func():
    y = 5   #지역
    print(x)
    print(y)
    return y     #이 부분 안해주면 아래 print(x, y)에서 적용이 안됨
#print(x,y)

""" #Error
x =10
def func1():  
    x = x + 1
    return x
func1()  """
#실행가능
x =10
def func1():  #연산만 할 수 있도록
    return x + 1
func1() 

#immutable(변경 할 수 없는) vs mutable(변경 할 수 있는)
#immutable
#숫자, 문자, 튜플
#mutable
#리스트, 딕셔너리, 셋

#원본 유지 x
data1 = {"x":10}
def func3(s):
    s["x"] += 1
func3(data1)
print(data1)  #원본 수정 출력  {'x': 11}  이렇게 나옴

#원본 유지 o
data2 = {"x":10}
def func4(s):
    data3 = s.copy()    #얕은 복사
    data3["x"] += 1
    return data3


new_data = func4(data2) 
func3(data2)        #원본
print(new_data)     #수정본