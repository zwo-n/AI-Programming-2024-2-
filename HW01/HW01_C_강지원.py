# 합계를 저장할 변수 정의 및 초기화
total = 0

# 범위 내의 숫자를 2씩 건너뛰며 홀수 추출
# 최대 숫자 길이(7자리 숫자)횟수까지 반복하며 각 자릿수 숫자를 합계에 저장
for i in range(1,1000000,2):
    odd = i
    for _ in range(0,7):
        if(odd < 10): 
            total+=odd
            break
        total+= odd%10
        odd//=10

# format을 이용해 결과값 출력
print("The sum of the digits of odd numbers")
print("From 1 to one million is {:,}.".format(total))