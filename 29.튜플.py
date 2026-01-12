#튜플
# ()
t = (10,20,30) #튜플
print(t)

t2 = 10,20,30 # 튜플 ()를 안쓴것과 같음
print(type(t2))

t3 = 10, # (10,) 둘처럼 값이 1개있는 튜플은 , 를 써주면 튜플이 됨
print(t[0], t[1], t[2])
#t[0] = 30   #Error 불변 자료형 (수정불가능)

for i in t:
    print(i)

#슬라이싱
print(t[1:])   # 리스트와 동일

#튜플 메서드
#count()  -  개수 파악
print(t.count(20))
#index()  -  위치 파악
print(t.index(20))

t = (10,20,30)
a,b,c = t
print(a,b,c)

#값 교환
x, y = 1, 2
x, y = y, x
print(x, y)