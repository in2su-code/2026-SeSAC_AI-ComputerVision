# 초보자를 위한 파이썬 300제 001~010 풀이
# 문제 출처: https://wikidocs.net/7014

# 001. 인사말 출력
print("Hello World")

# 002. 작은따옴표가 들어 있는 문자열
print("Mary's cosmetics")

# 003. 큰따옴표가 들어 있는 문자열
print('신씨가 소리질렀다. "도둑이야".')

# 004. 원시 문자열(r"...")을 사용해 역슬래시를 그대로 출력한다.
print(r"C:\Windows")

# 005. \n은 줄바꿈, \t는 탭이다.
greeting = "안녕하세요.\n만나서\t\t반갑습니다."
print(greeting)

# 006. 쉼표로 전달한 두 값 사이에 기본 구분자인 공백 한 칸이 들어간다.
print("오늘은", "일요일")

# 007. 값 사이에 세미콜론 넣기
print("naver", "kakao", "sk", "samsung", sep=";")

# 008. 값 사이에 슬래시 넣기
print("naver", "kakao", "sk", "samsung", sep="/")

# 009. 첫 출력 끝의 줄바꿈을 없애 두 문자열을 붙인다.
print("first", end="")
print("second")

# 010. 나눗셈 결과 출력
result = 5 / 3
print(result)
