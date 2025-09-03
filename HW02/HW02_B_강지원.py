# 10,000 부터 99,999까지 반복문 범위 설정
# num을 4배한 수를 리스트로 만들고 [::-1] 을 이용해 배열 뒤집기
# 기존의 num 또한 타입을 리스트로 동일하게 만들고 비교
# 비교 값이 true, 즉 special_num을 찾았다면 반복문 종료
for num in range(10**4, 10**5):
    reversed_num = list(str(num*4))
    reversed_num.reverse()
    reversed_num = ''.join(reversed_num)

    if(num == int(reversed_num)):
        special_num = num
        break

# format을 이용해 결과값 반환
print("Since 4 * {0} is {1},".format(special_num,special_num*4))
print("The special number is {0}.".format(special_num))