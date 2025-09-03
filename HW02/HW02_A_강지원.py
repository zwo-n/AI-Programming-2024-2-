# num_list의 원소는 숫자로 이루어져야 함
# 입력 값에 포함된 대괄호를 제거하기 위해 replace로 괄호를 공백으로 바꿈
# split과 map을 이용해 값을 쉼표를 기준으로 분리하고 정수로 바꾸어 리스트에 저장
num_list = list(map(int,input("Enter measurements as a list: ").replace('[','').replace(']','').split(',')))

# num_list의 중앙값 인덱스 구하기
median_index =len(num_list)//2

# num_list 배열 개수가 홀수라면 중앙값 인덱스에 해당하는 값을 median으로 지정
# num_list 배열 개수가 짝수라면 두 중앙값의 평균을 median으로 지정
if(len(num_list)%2 !=0):
    num_list.sort()
    median = num_list[median_index]
else:
    median = (num_list[median_index] + num_list[median_index -1])/2

# format을 이용해 결과값 반환
print("Medain: {0}".format(median))