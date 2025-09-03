# Units.txt파일을 읽기 모드로 열기
# dictionary를 생성 후, file을 한 줄씩 읽으며 ","를 기준으로 값을 분리
# 분리 시, 앞에 있는 값을 key값, 뒤에 있는 값을 value로 보고 dictionary에 추가
# 파일 닫은 후, 해당 dictionary 반환
def populateDictionary():  
    file = open("Units.txt",'r')
    UnitDict = dict()
    for line in file:
        key, value = line.strip().split(",")
        UnitDict[key] = float(value)
    file.close()
    return UnitDict

# 현재 단위와 변경할 단위, 현재 단위로의 길이를 입력 받고 반환
def getInput():
    orig = input("Unit to convert from: ")
    dest = input("Unit to convert to: ")
    length = float(input("Enter length in {0}: ".format(orig)))
    return orig, dest, length

def main():
    feet = populateDictionary()
    orig, dest, length = getInput()
    answer = length * feet[orig] / feet[dest]
    print("Length in {0}: {1:,.4f}".format(dest, answer))
main()