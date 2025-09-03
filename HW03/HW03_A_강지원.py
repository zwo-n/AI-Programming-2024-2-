# os.path.isfile을 사용하기 위해 라이브러리 불러오기
import os.path 

# Names.txt가 존재하는지 확인
# 존재한다면 파일을 읽기 모드로 열고 한줄씩 읽어와 여백을 제거한후 set에 저장
# 다 읽은 후 Names.txt 닫고 해당 set 반환
# 존재하지 않는다면 텍스트 출력 후 exit()으로 프로그램 종료
def readSetFromFile():
    if os.path.isfile("Names.txt"):
        file = open("Names.txt",'r')
        mySet = set(line.strip() for line in file)
        file.close()
        return mySet
    else:
        print("Name.txt does not exist.\nTerminate program.")
        exit()

# inpu을 이용해 추가하고자 하는 이름 입력받고 해당 이름 반환
def InputName():
    name = input("Enter a first name to be included: ")
    return name

# set 내에 추가하고자 하는 이름이 존재하는 지 확인
# 존재한다면 텍스트 출력 후 원래의 set을 반환
# 존재하지 않는다면 set에 add를 이용해 name을 추가하고 텍스트 출력 후 수정된 set 반환
def insertSet(mySet, name):
    if name in mySet:
        print("{0} is already in Names.txt".format(name))
    else:
        mySet.add(name)
        print("{0} is added in Names.txt".format(name))
    
    return mySet

# Names.txt에 데이터를 쓰기 위해 'w', 쓰기 모드로 열기
# 정렬된 집합 내의 데이터들을 for문을 이용해 개행문자와 함께 쓰기
# 쓰기 종료 후 파일 닫기
def writeToFile(modifiedSet):
    WriteFile = open("Names.txt",'w')
    for name in sorted(modifiedSet):
        WriteFile.write(name+'\n')
    WriteFile.close()

#implement functions
def main():
    mySet = readSetFromFile()
    name = InputName()
    modifiedSet = insertSet(mySet, name)
    writeToFile(modifiedSet)
main()