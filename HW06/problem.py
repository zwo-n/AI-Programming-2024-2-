import random
import math


class Problem:
    def __init__(self):
        self._solution = []
        self._value = 0
        self._numEval = 0

    def setVariables(self):
        pass
    
    def randomInit(self):
        pass

    def evaluate(self):
        pass

    def mutants(self):
        pass

    def randomMutant(self, current):
        pass

    def describe(self):
        pass

    def storeResult(self, solution, value):
        self._solution = solution
        self._value = value

    def report(self):
        print()
        print("Total number of evaluations: {0:,}".format(self._numEval))


class Numeric(Problem):
    def __init__(self):
        Problem.__init__(self)
        self._expression = ''
        self._domain = []     # domain as a list
        self._delta = 0.01    # Step size for axis-parallel mutation

        self._alpha = 0.01    # Update rate for gradient descent
        self._dx = 10 ** (-4) # Increment for calculating derivative
    
    ### Numeric methods
    def getDelta(self):
        return self._delta
    
    def getAlpha(self):
        return self._alpha
    
    def getDx(self):
        return self._dx
    
    # x의 함수 값이 v일 때의 기울기를 계산하여
    # self.isLegal를 이용해 domain 범위 내에 존재하는 지 확인
    # 존재한다면 xCopy 반환, 존재하지 않는다면 원래 값 x 반환하는 메서드
    def takeStep(self,x,v):
        grad = self.gradient(x,v)
        xCopy= x[:]
        for i in range(len(xCopy)):
            xCopy[i] = xCopy[i] - self._alpha * grad[i]
        
        if self.isLegal(xCopy):
            return xCopy
        else:
            return x
    
    # 반복문을 이용해 domain 범위 내에 존재하지 않는 값이 있다면 false를 반환하는 메서드
    def isLegal(self,x):
        low = self._domain[1]
        up = self._domain[2]
        result = True

        for i in range(len(x)):
            if x[i] < low[i] or up[i] < x[i]:
                result = False
                break
        return result

    # 편미분을 통해 기울기를 구하고 기울기 리스트를 반환하는 메서드
    def gradient(self,x,v):
        grad = []
        for i in range(len(x)):
            xCopyH = x[:]
            xCopyH[i] += self._dx
            g = (self.evaluate(xCopyH) - v) / self._dx
            grad.append(g)
        return grad

    def setVariables(self):
        filename = input("Enter the file name of a function: ")
        file = open(filename,'r')
        # expression 대신 self._expression에 저장
        self._expression = file.readline()

        varNames = []
        low = []
        up = []

        line = file.readline()
        while line != "":
            data = line.split(',')
            varNames.append(data[0])
            low.append(float(data[1]))
            up.append(float(data[2]))
            line = file.readline()
        file.close()
        
        # domain 대신 self._domain에 저장
        self._domain = [varNames,low,up]
        print(self._domain)
        

    def describe(self):
        print()
        print("Objective function:")

        # self._expression을 이용해 바로 출력
        print(self._expression)   
        print("Search space:")

        # p=(expression, domain)에서 domain을 분리해내는 것이 아닌 
        # self._domain 그대로 이용
        varNames = self._domain[0] 
        low = self._domain[1]
        up = self._domain[2]

        for i in range(len(low)):
            print(" " + varNames[i] + ":", (low[i], up[i])) 

    
    def report(self):
        print()
        print("Solution found: ")
        # coordinate 메서드 호출
        print(self.coordinate())
        # minimum 대신 self._value이용
        print("Minimum value : {0:,.3f}".format(self._value))
        Problem.report(self)

    def coordinate(self):
        # solution 대신 self._solution 이용
        c = [round(value,3) for value in self._solution]
        return tuple(c)
    
    def randomInit(self):
        # domain 대신 self._domain 이용
        init = [random.uniform(low,up) for low, up in zip(self._domain[1],self._domain[2])]
        return init   

    def evaluate(self,current):  
        # global NumEval 대신 클래스 변수 self._numEval 이용  
        self._numEval += 1   
        # domain 대신 self._domain 이용    
        varNames = self._domain[0]  
        for i in range(len(varNames)):
            assignment = varNames[i] + '=' + str(current[i])
            exec(assignment)
        return eval(self._expression)
    
    # 기존에는 파라미터로 p값과 delta값을 전달 받았지만, 현재 코드에서는 self._domain과 self._delta를 이용하므로 파라미터 값 전달받지 않음
    def mutate(self,current, i, d):
        mutant = current[:]
        # domain 대신 self._domain 이용 
        l = self._domain[1][i]     # Lower bound of i-th
        u = self._domain[2][i]     # Upper bound of i-th
        if l <= (mutant[i] + d) <= u:
            mutant[i] += d
        return mutant
    
    # 기존에는 파라미터로 p값을 전달 받았지만, 현재 코드에서는 self._domain을 이용하므로 파라미터 값 전달받지 않음
    def mutants(self,current):
        neighbors = [] 
        for i in range(len(current)):
            for d in [-self._delta, self._delta]:
                mutant = self.mutate(current, i, d)
                neighbors.append(mutant)
        return neighbors 
    
    def randomMutant(self, current):
        i = random.randint(0, len(current) - 1)
        if random.uniform(0, 1) > 0.5:
            # self.getDelta 메서드 이용
            d = self.getDelta()
        else:
            d = -self.getDelta()
        # self를 이용하여 mutate 메서드를 호출함.
        return self.mutate(current, i, d) 


class Tsp(Problem):
    def __init__(self):
        Problem.__init__(self)
        self._numCities = 0
        self._locations = []       
        self._distanceTable = []

    ### Tsp methods

    def setVariables(self):
        fileName = input("Enter the file name of a TSP: ")
        infile = open(fileName, 'r')
        # numCities 대신 self._numCities 이용
        self._numCities = int(infile.readline())
        line = infile.readline()  
        
        # locations 대신 self._locations 이용
        while line != '':
            self._locations.append(eval(line)) 
            line = infile.readline()
        infile.close()
        # table 대신 self._distanceTable 이용
        self._distanceTable = self.calcDistanceTable()
       
    def calcDistanceTable(self):
        table = [[0] * self._numCities for _ in range(self._numCities)]
    
        # math.sqrt를 이용해 두 도시 사이의 거리를 계산 후 table에 저장
        for i in range(self._numCities):
            for j in range(self._numCities):
                dist = round(math.sqrt((self._locations[i][0] - self._locations[j][0]) ** 2 + ((self._locations[i][1] - self._locations[j][1]) ** 2)),1)
                table[i][j] = dist
        return table

    def randomInit(self):   # Return a random initial tour
        # p[0] 대신 self._numCities
        init = list(range(self._numCities))
        random.shuffle(init)
        return init

    def evaluate(self,current):
        # global NumEval 대신, 클래스 변수 self._numEval 이용
        self._numEval +=1
        cost =0
        # p[0] 대신 self._numCities, p[2] 대신 self._distanceTable
        for i in range(self._numCities -1):
            city1 = current[i]
            city2 = current[i+1]
            cost += self._distanceTable[city1][city2]
        cost += self._distanceTable[current[-1]][current[0]]
        return cost
    
    def mutants(self, current):
        # p[0] 대신 self._numCities로 변경
        n = self._numCities
        neighbors = []
        count = 0
        triedPairs = []
        while count <= n:
            i, j = sorted([random.randrange(n) for _ in range(2)])
            if i < j and [i, j] not in triedPairs:
                triedPairs.append([i, j])
                curCopy = self.inversion(current, i, j)
                count += 1
                neighbors.append(curCopy)
        return neighbors
    
    def inversion (self, current, i , j):
        curCopy = current[:]
        while i < j:
            curCopy[i], curCopy[j] = curCopy[j], curCopy[i]
            i += 1
            j -= 1
        return curCopy

    def randomMutant(self, current):
        while True:
            # p[0] 대신 self._numCities이용
            i, j = sorted([random.randrange(self._numCities)
                        for _ in range(2)])
            if i < j:
                # self.inversion 메서드 호출
                curCopy = self.inversion(current, i, j)
                break
        return curCopy
    
    def describe(self):
        print()
        print("Number of cities:", self._numCities)
        print("City locations:")
        # p[0] 대신 self._numCities 이용
        # p[1] 대신 self._loacaitons 이용
        for i in range(self._numCities):
            print("{0:>12}".format(str(self._locations[i])), end = '')
            if i % 5 == 4:
                print()

    def report(self):
        print()
        print("Best order of visits:")
        # self.tenPerRow 호출
        self.tenPerRow()
        # minimum 대신 self._value 이용
        print("Minimum tour cost: {0:,}".format(round(self._value)))
        print()
        # NumEval self._numEval 이용
        print("Total number of evaluations: {0:,}".format(self._numEval))
                
    def tenPerRow(self):
        # solution 대신 self._solution 이용
        for i in range(len(self._solution)):
            print("{0:>5}".format(self._solution[i]), end='')
            if i % 10 == 9:
                print()

