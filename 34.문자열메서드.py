text = "  Hello Python World  "
print("원본 문자열:", repr(text))  #repr : '' 안에 원본 문자열을 그대로 출력해줌
print("-" * 40)

# 1) strip / lstrip / rstrip : 공백 제거
print("strip():", repr(text.strip()))       #양 끝의 공백만 날려줌
print("lstrip():", repr(text.lstrip()))     #왼쪽만 날려줌
print("rstrip():", repr(text.rstrip()))     #오른쪽만 날려줌
print("-" * 40)

# 2) lower / upper / title : 대소문자 변환
print("lower():", text.lower())     #전부 소문자로
print("upper():", text.upper())     #전부 대문자로
print("title():", text.title())
print("-" * 40)

# 3) replace : 문자열 치환
print("replace('Python', 'AI'):", text.replace("Python", "AI"))
print("-" * 40)

# 4) split : 문자열 나누기
words = text.split()    #공백기준 / 안에 "o"같이 넣으면 해당 값 기준으로 분리됨
print("split():", words)
print("-" * 40)

# 5) join : 리스트 → 문자열
joined = "-".join(words)    #쉼표대신에 "-"가 들어감
print("join():", joined)    
print("-" * 40)

# 6) count : 특정 문자열 개수
print("count('o'):", text.count("o"))
print("-" * 40)

# 7) find / index : 위치 찾기
print("find('Python'):", text.find("Python"))
# find는 없으면 -1 반환

print("index('Python'):", text.index("Python"))
# index는 없으면 오류 발생 (ValueError)
print("-" * 40)

# 8) startswith / endswith : 시작/끝 검사
print("startswith('  Hello'):", text.startswith("  Hello"))     #True or False
print("endswith('World  '):", text.endswith("World  "))
print("-" * 40)

# 9) isdigit / isalpha / isalnum : 문자열 성질 검사
s1 = "123"
s2 = "abc"
s3 = "abc123"

print("isdigit():", s1.isdigit())   #문자인데 숫자로만 이루어졌는지
print("isalpha():", s2.isalpha())   #문자인데 문자로만 이루어졌는지
print("isalnum():", s3.isalnum())   #문자인데 숫자+문자로 되어있는지 / 공백x, 특수문자x
print("-" * 40)

# 10) len : 문자열 길이
print("len(text):", len(text))
