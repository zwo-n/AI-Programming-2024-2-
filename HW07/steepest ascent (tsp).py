from problem import Tsp

def main():
    # Tsp 객체 생성
    p = Tsp()
    p.setVariables()
        
    steepestAscent(p)
    p.describe()
    
    displaySetting()
    # Report results
    p.report()

def steepestAscent(p):
    # Tsp 객체 p를 통해 randomInit 메서드 호출
    current = p.randomInit()   
    # Tsp 객체 p를 통해 evalute 메서드 호출
    valueC = p.evaluate(current)
    while True:
        # Tsp 객체 p를 통해 mutants 메서드 호출
        neighbors = p.mutants(current)
        # 아래 정의된 bestOf 호출
        (successor, valueS) = bestOf(neighbors,p)
        if valueS >= valueC:
            break
        else:
            current = successor
            valueC = valueS
    # Tsp 객체 p를 통해 storeResult 메서드 호출
    p.storeResult(current, valueC)

def bestOf(neighbors, p): ###
    # Tsp 객체 p를 통해 evaluate 메서드 호출
    best = min(neighbors, key = lambda neighbor: p.evaluate(neighbor))
    bestValue = p.evaluate(best)
    return best, bestValue

def displaySetting():
    print()
    print("Search algorithm: Steepest-Ascent Hill Climbing")

main()
