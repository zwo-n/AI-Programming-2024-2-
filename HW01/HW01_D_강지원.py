# 반발계수와 초기높이 float로 입력받기
rest = float(input("Enter coefficient of restitution: "))
height = float(input("Enter initial height in meters: "))

# 공이 튀기는 횟수와 총 이동거리 정의 및 초기화
cnt_bounce = 0
total_height = 0

# 처음에 공이 떨어지는 높이 길이를 총 이동거리에 합산
total_height += height

# 튀어오르는 높이가 0.1미터보다 작아질때까지 반복
# 높이에 반발계수를 곱하고 공이 그 값만큼 올라왔다 떨어지므로 2배한 값을 합산
# 반복 시, bounce된 횟수 1씩 증가
while(height*rest>=0.1):
    height *=rest
    total_height += height*2
    cnt_bounce +=1

# 0.1미터 미만의 높이로 튀어오르기 전 마지막으로 바닥에 bounce된 횟수 합산
cnt_bounce+=1 

#format을 이용해 결과 출력
print("Number of bounces: {:}".format(cnt_bounce))
print("Meters traveled: {:.2f}".format(total_height) )

