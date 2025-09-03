from numeric import *


def main():
    # Create an instance of numerical optimization problem
    p = createProblem()   # 'p': (expr, domain)
    # Call the search algorithm
    solution, minimum = steepestAscent(p)
    # Show the problem and algorithm settings
    describeProblem(p)
    displaySetting()
    # Report results
    displayResult(solution, minimum)

def steepestAscent(p):
    current = randomInit(p) # 'current' is a list of values
    valueC = evaluate(current, p)
    while True:
        neighbors = mutants(current, p)
        successor, valueS = bestOf(neighbors, p)
        if valueS >= valueC:
            break
        else:
            current = successor
            valueC = valueS
    return current, valueC

def mutants(current, p): ###
    # mutant를 저장할 빈 리스트 생성
    neighbors = [] # neighbors : 가능한 모든 이웃 경우의 수

    # 각 변수에 대해 -DELTA, DELTA범위 내에서 mutate함수를 이용해 mutant 생성 후 리스트에 저장
    for i in range(len(current)):
        for delta in [-DELTA, DELTA]:
            mutant = mutate(current, i, delta, p)
            neighbors.append(mutant)
    return neighbors     # Return a set of successors

def bestOf(neighbors, p): ###
    # evaluate 와 min을 이용해 거리가 가장 짧은 이웃 추출
    best = min(neighbors, key = lambda neighbor: evaluate(neighbor,p))
    # evaluate를 이용해 거리가 가장 짧은 이웃과의 그 거리를 반환 
    bestValue = evaluate(best,p)
    return best, bestValue

def displaySetting():
    print()
    print("Search algorithm: Steepest-Ascent Hill Climbing")
    print()
    print("Mutation step size:", DELTA)

main()
