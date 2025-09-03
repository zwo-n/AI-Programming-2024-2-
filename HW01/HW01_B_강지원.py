# 기본 급여 값 float로 입력받기
begin_salary = float(input("Enter beginning salary: " ))

# 급여 5퍼센트씩 4번 증가시키기
salary_1 = begin_salary * 1.05
salary_2 = salary_1 * 1.05
salary_3 = salary_2 * 1.05
salary_4 = salary_3 * 1.05

# 급여 변화 백분율 구하기
change = (salary_4 - begin_salary)/ begin_salary * 100

# format을 이용해 결과값 출력하기
print("New salary: ${:,.2f}".format(salary_4))
print("Change: {:.2f}%".format(change))
