#from numeric import *
from problem import Numeric


def main():
    # Numeric 객체 생성
    p = Numeric()
    p.setVariables()

    steepestAscent(p)

    p.describe()
    displaySetting(p)

    p.report()
    
def steepestAscent(p):
    # Numeric 객체 p를 통해 randomInit 메서드 호출
    current = p.randomInit() 
    # Numeric 객체 p를 통해 evaluate 메서드 호출
    valueC = p.evaluate(current)
    while True:
        # Numeric 객체 p를 통해 mutants 메서드 호출
        neighbors = p.mutants(current)
        # 아래 정의된 bestOf 호출
        successor, valueS = bestOf(neighbors, p)
        if valueS >= valueC:
            break
        else:
            current = successor
            valueC = valueS
    # Numeric 객체 p를 통해 storeResult 메서드 호출
    p.storeResult(current, valueC)

def bestOf(neighbors, p): 
    best = neighbors[0]
    # Numeric 객체 p를 통해 evaluate 메서드 호출
    bestValue = p.evaluate(best)
    for i in range(1,len(neighbors)):
        newValue = p.evaluate(neighbors[i])
        if(newValue < bestValue):
            best = neighbors[i]
            bestValue = newValue
    return best, bestValue

def displaySetting(p):
    print()
    print("Search algorithm: Steepest-Ascent Hill Climbing")
    print()
    # Numeric 객체 p를 통해 getDelta 메서드 호출
    print("Mutation step size:", p.getDelta())

main()
