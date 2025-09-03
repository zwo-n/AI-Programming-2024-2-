class Quizzes:

    # 리스트를 입력받고 객체를 초기화 .
    def __init__(self, listOfGrades):
        self.listOfGrades = listOfGrades

    # newList에 원래 리스트를 복사.
    # remove 메소드를 이용해 가장 작은 값을 지움.
    # 5개의 Grade의 평균 반환. 평균을 실수로 나타내기 위해 5.0으로 나눔.
    def average(self):
        newList = self.listOfGrades[:]
        newList.remove(min(newList))
        return sum(newList)/5.0

    # "Quiz average: " 에 문자열로 변환한 평균을 덧붙여 출력할 문자열 반환.
    def __str__(self):
        return "Quiz average: " + str(self.average())
    

def main():
    # 빈 리스트를 선언.
    # 반복문을 통해서 값을 입력받고 리스트에 넣기
    listOfGrades =[]
    for i in range(1,7):
        listOfGrades.append(int(input("Enter grade on quiz " + str(i) + ": " )))

    q = Quizzes(listOfGrades)
    print(q)
main()