from problem import Tsp

LIMIT_STUCK = 100 # Max number of evaluations enduring no improvement


def main():
    # Tsp 객체 생성
    p = Tsp()
    p.setVariables()   
    # 아래 정의된 함수 firstChoice실행
    firstChoice(p)
    p.describe()
    # 아래 정의된 displaySetting 실행
    displaySetting()
    p.report()


def firstChoice(p):
    # Tsp 객체 p를 통해 randomInit 메서드 호출
    current = p.randomInit()  
    # Tsp 객체 p를 통해 evaluate 메서드 호출
    valueC = p.evaluate(current)
    i = 0
    while i < LIMIT_STUCK:
        # Tsp 객체 p를 통해 randomMutant 메서드 호출
        successor = p.randomMutant(current)
        # Tsp 객체 p를 통해 evaluate 메서드 호출
        valueS = p.evaluate(successor)
        if valueS < valueC:
            current = successor
            valueC = valueS
            i = 0              
        else:
            i += 1
    # Tsp 객체 p를 통해 storeResult 메서드 호출
    p.storeResult(current, valueC)


def displaySetting():
    print()
    print("Search algorithm: First-Choice Hill Climbing")

main()
