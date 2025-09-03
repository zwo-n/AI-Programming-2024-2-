from problem import Numeric
LIMIT_STUCK = 100 # Max number of evaluations enduring no improvement


def main():
    # Numeric 객체 생성
    p = Numeric()
    p.setVariables()   

    firstChoice(p)

    p.describe()
    displaySetting(p)

    p.report()

def firstChoice(p):
    # Numeric 객체 p를 통해 randomInit 메서드 호출
    current = p.randomInit() 
    # Numeric 객체 p를 통해 evaluate 메서드 호출
    valueC = p.evaluate(current)
    i = 0
    while i < LIMIT_STUCK:
        # Numeric 객체 p를 통해 randomMutant 메서드 호출
        successor = p.randomMutant(current)
        valueS = p.evaluate(successor)
        if valueS < valueC:
            current = successor
            valueC = valueS
            i = 0              # Reset stuck counter
        else:
            i += 1
    # Numeric 객체 p를 통해 storeResult 메서드 호출
    p.storeResult(current, valueC)


def displaySetting(p):
    print()
    print("Search algorithm: First-Choice Hill Climbing")
    print()
    # Numeric 객체 p를 통해 getDelta 메서드 호출
    print("Mutation step size:", p.getDelta())

main()
