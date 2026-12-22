# 실습 1. 파이썬 변수 이름으로 쓸 수 있으면 O, 쓸 수 없으면 X
answer_1 = "O"  # age
answer_2 = "X"  # 2nd_day: 숫자로 시작할 수 없다.
answer_3 = "X"  # body-weight: 하이픈을 쓸 수 없다.
answer_4 = "O"  # patient2
answer_5 = "X"  # for: 파이썬 예약어다.
answer_6 = "O"  # _step

print("age:", answer_1)
print("2nd_day:", answer_2)
print("body-weight:", answer_3)
print("patient2:", answer_4)
print("for:", answer_5)
print("_step:", answer_6)

# 실습 2. 총 진료비에서 환자 부담금과 건강보험 부담금 계산
total_cost = 40000
patient_rate = 30
insurance_rate = 70

# 이 예제에서는 나머지 없이 나누어떨어지므로 정수 나눗셈을 사용한다.
patient_cost = total_cost * patient_rate // 100
insurance_cost = total_cost * insurance_rate // 100

print()
print("환자 부담금:", patient_cost, "원")
print("건강보험 부담금:", insurance_cost, "원")
