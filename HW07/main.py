
from problem import *
from optimizer import *

def main():
    # 문제 선택
    p, pType = selectProblem()
    # 알고리즘 선택
    alg = selectAlgorithm(pType)
    # 탐색 알고리즘 호출
    alg.run(p)
    # 문제 결과 보여주기
    p.describe()
    # 알고리즘 세팅 보여주기
    alg.displaySetting()
    # 결과 보여주기
    p.report()

#문제 선택 메서드
def selectProblem():
    print("Select the problem type: ")
    print("  1. Numerical Optimization")
    print("  2. TSP")
    # 문제 유형 입력 받기
    # 1이면,  Numeric 객체 저장
    # 2이면, Tsp 객체 저장
    pType = int(input("Enter the numebr: "))
    if pType ==1:
        p = Numeric()
    elif pType==2:
        p = Tsp()
    p.setVariables()
    return p,pType

# 알고리즘 선택 메서드
def selectAlgorithm(pType):
    print()
    print("Select the search algorithm:")
    print("  1. Steepest-Ascent")
    print("  2. First-Choice")
    print("  3. Gradient Descent")

    # invalid 메서드를 이용해 유효한 경우인지 확인
    # 유효하지 않은 경우 반복문을 통해 다시 값을 입력받음
    # 유효한 경우 반복문을 빠져나감
    while True:
        aType = int(input("Enter the number: "))
        if not invalid(pType,aType):
            break
    optimizers = {1:'SteepestAscent()',
                  2:'FirstChoice()',
                  3:'GradientDescent()'}
    alg = eval(optimizers[aType])
    alg.setVariables(pType)
    return alg

# 유효하지 않은 경우 True를 반환하는 메서드
# 유효하지 않은 경우 : tsp 문제를 택하고 gradient descent알고리즘을 택하는 경우
def invalid(pType, aType):
    if pType ==2 and aType ==3:
        print("You cannot choose Gradient Descent")
        print("    unless your want a function optimization.")
        return True
    else:
        return False

main()
