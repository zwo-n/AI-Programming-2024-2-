import random
import math

DELTA = 0.01   # Mutation step size
NumEval = 0    # Total number of evaluations


def createProblem(): ###
   ## Read in an expression and its domain from a file.
    # 파일명 입력받고 파일 읽기모드로 열기
    filename = input("Enter the file name of a function: ")
    file = open(filename,'r')
    
    ## 'expression' is a string.
    # 파일의 첫 줄에 있는 수식 읽어오기
    expression = file.readline().strip()

    # 리스트 정의
    ## 'varNames' is a list of variable names.
    varNames = []
    ## 'low' is a list of lower bounds of the varaibles.
    low = []
    ## 'up' is a list of upper bounds of the varaibles.
    up = []

    # 한 줄 씩 읽으며 varNames, low, up 에 저장
    for line in file:
        contents = line.strip().split(',')
        varNames.append(contents[0])
        low.append(float(contents[1]))
        up.append(float(contents[2]))

    ## 'domain' is a list of 'varNames', 'low', and 'up'.
    domain = [varNames,low,up]
    
    file.close()
 
    ## Then, return a problem 'p'.
    ## 'p' is a tuple of 'expression' and 'domain'.
    return expression, domain

def randomInit(p): ###
    # p=(expression, domain) 로 구성되므로 여기서 사용할 domain만 꺼내기
    domain = p[1]
    # random.uniform을 이용해 low 와 up 사이의 무작위 실수 값을 추출해 리스트에 저장
    init = [random.uniform(low,up) for low, up in zip(domain[1],domain[2])]
    return init    # Return a random initial point
                   # as a list of values
                   
def evaluate(current, p):
    ## Evaluate the expression of 'p' after assigning
    ## the values of 'current' to the variables
    global NumEval
    
    NumEval += 1
    expr = p[0]         # p[0] is function expression
    varNames = p[1][0]  # p[1] is domain: [varNames, low, up]
    for i in range(len(varNames)):
        assignment = varNames[i] + '=' + str(current[i])
        exec(assignment)
    return eval(expr)

def mutate(current, i, d, p): ## Mutate i-th of 'current' if legal
    curCopy = current[:]
    domain = p[1]        # [VarNames, low, up]
    l = domain[1][i]     # Lower bound of i-th
    u = domain[2][i]     # Upper bound of i-th
    if l <= (curCopy[i] + d) <= u:
        curCopy[i] += d
    return curCopy

def describeProblem(p):
    print()
    print("Objective function:")
    print(p[0])   # Expression
    print("Search space:")
    varNames = p[1][0] # p[1] is domain: [VarNames, low, up]
    low = p[1][1]
    up = p[1][2]
    for i in range(len(low)):
        print(" " + varNames[i] + ":", (low[i], up[i])) 

def displayResult(solution, minimum):
    print()
    print("Solution found:")
    print(coordinate(solution))  # Convert list to tuple
    print("Minimum value: {0:,.3f}".format(minimum))
    print()
    print("Total number of evaluations: {0:,}".format(NumEval))

def coordinate(solution):
    c = [round(value, 3) for value in solution]
    return tuple(c)  # Convert the list to a tuple