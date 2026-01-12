
def attempt_float(x):
    while x == True:
        try:
            x==False
            return float(x)
        except ValueError:
            x == True
            return "잘못된 입력입니다"  
a = input("숫자을 입력하세요 :")
print(attempt_float(a))