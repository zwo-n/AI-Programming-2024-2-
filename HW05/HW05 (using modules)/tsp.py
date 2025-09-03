import random
import math

NumEval = 0    # Total number of evaluations


def createProblem():
    ## Read in a TSP (# of cities, locatioins) from a file.
    ## Then, create a problem instance and return it.
    fileName = input("Enter the file name of a TSP: ")
    infile = open(fileName, 'r')
    # First line is number of cities
    numCities = int(infile.readline())
    locations = []
    line = infile.readline()  # The rest of the lines are locations
    while line != '':
        locations.append(eval(line)) # Make a tuple and append
        line = infile.readline()
    infile.close()
    table = calcDistanceTable(numCities, locations)
    return numCities, locations, table

def calcDistanceTable(numCities, locations): ###
    # table을 numCities X numCities 크기의 이중 리스트로 선언
    table = [[0] * numCities for _ in range(numCities)]
    
    # math.sqrt를 이용해 두 도시 사이의 거리를 계산 후 table에 저장
    for i in range(numCities):
        for j in range(numCities):
            dist = math.sqrt((locations[i][0] - locations[j][0]) ** 2 + ((locations[i][1] - locations[j][1]) ** 2))
            table[i][j] = dist
    return table # A symmetric matrix of pairwise distances

def randomInit(p):   # Return a random initial tour
    n = p[0]
    init = list(range(n))
    random.shuffle(init)
    return init


def evaluate(current, p): ###
    ## Calculate the tour cost of 'current'
    ## 'p' is a Problem instance
    ## 'current' is a list of city ids

    cost = 0

    # 평가 횟수를 세기 위해 global로 정의
    # 함수 실행 시, 1씩 증가
    global NumEval
    NumEval +=1

    # 도시들을 순회하며 현재 도시와 다음 도시 사이의 비용을 계산하여 더함
    for i in range(len(current) -1):
        city1 = current[i]
        city2 = current[i+1]
        cost += p[2][city1][city2]

    # 마지막 도시에서 시작 도시로 되돌아가는 경로 비용 합산
    cost += p[2][current[-1]][current[0]]

    return cost

def inversion(current, i, j):  # Perform inversion
    curCopy = current[:]
    while i < j:
        curCopy[i], curCopy[j] = curCopy[j], curCopy[i]
        i += 1
        j -= 1
    return curCopy

def describeProblem(p):
    print()
    n = p[0]
    print("Number of cities:", n)
    print("City locations:")
    locations = p[1]
    for i in range(n):
        print("{0:>12}".format(str(locations[i])), end = '')
        if i % 5 == 4:
            print()

def displayResult(solution, minimum):
    print()
    print("Best order of visits:")
    tenPerRow(solution)       # Print 10 cities per row
    print("Minimum tour cost: {0:,}".format(round(minimum)))
    print()
    print("Total number of evaluations: {0:,}".format(NumEval))

def tenPerRow(solution):
    for i in range(len(solution)):
        print("{0:>5}".format(solution[i]), end='')
        if i % 10 == 9:
            print()

