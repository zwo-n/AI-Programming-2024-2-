import random
import math
from setup import Setup

# Setup을 부모클래스로 설정
class Problem(Setup): 
    def __init__(self):
        Setup.__init__(self)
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

    
    ### Numeric methods
    def getDelta(self): # setup.py에 정의된 delta값 가져오기
        return self._delta
    def getAlpha(self): # setup.py에 정의된 alpha값 가져오기
        return self._alpha
    def getdx(self): # setup.py에 정의된 dx값 가져오기
        return self._dx
    
    def takeStep(self,x,v):
        grad = self.gradient(x,v)
        xCopy= x[:]
        for i in range(len(xCopy)):
            xCopy[i] = xCopy[i] - self._alpha * grad[i]
        
        if self.isLegal(xCopy):
            return xCopy
        else:
            return x
    
    def isLegal(self,x):
        low = self._domain[1]
        up = self._domain[2]
        result = True

        for i in range(len(x)):
            if x[i] < low[i] or up[i] < x[i]:
                result = False
                break
        return result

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

        self._domain = [varNames,low,up]
        print(self._domain)
        

    def describe(self):
        print()
        print("Objective function:")
        print(self._expression)   
        print("Search space:")

        varNames = self._domain[0] 
        low = self._domain[1]
        up = self._domain[2]

        for i in range(len(low)):
            print(" " + varNames[i] + ":", (low[i], up[i])) 
    
    def report(self):
        print()
        print("Solution found: ")
        print(self.coordinate())
        print("Minimum value : {0:,.3f}".format(self._value))
        Problem.report(self)

    def coordinate(self):
        c = [round(value,3) for value in self._solution]
        return tuple(c)
    
    def randomInit(self):
        init = [random.uniform(low,up) for low, up in zip(self._domain[1],self._domain[2])]
        return init   

    def evaluate(self,current):  
        self._numEval += 1   
        varNames = self._domain[0]  
        for i in range(len(varNames)):
            assignment = varNames[i] + '=' + str(current[i])
            exec(assignment)
        return eval(self._expression)
    
    def mutate(self,current, i, d):
        mutant = current[:]
        l = self._domain[1][i]     # Lower bound of i-th
        u = self._domain[2][i]     # Upper bound of i-th
        if l <= (mutant[i] + d) <= u:
            mutant[i] += d
        return mutant
    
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
            d = self.getDelta()
        else:
            d = -self.getDelta()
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
        self._numCities = int(infile.readline())
        line = infile.readline()  
        
        while line != '':
            self._locations.append(eval(line)) 
            line = infile.readline()
        infile.close()
        self._distanceTable = self.calcDistanceTable()
       
    def calcDistanceTable(self):
        table = [[0] * self._numCities for _ in range(self._numCities)]

        for i in range(self._numCities):
            for j in range(self._numCities):
                dist = round(math.sqrt((self._locations[i][0] - self._locations[j][0])\
                        ** 2 + ((self._locations[i][1] - self._locations[j][1]) ** 2)),1)
                table[i][j] = dist
        return table

    def randomInit(self):  
        init = list(range(self._numCities))
        random.shuffle(init)
        return init

    def evaluate(self,current):
        self._numEval +=1
        cost =0
        for i in range(self._numCities -1):
            city1 = current[i]
            city2 = current[i+1]
            cost += self._distanceTable[city1][city2]
        cost += self._distanceTable[current[-1]][current[0]]
        return cost
    
    def mutants(self, current):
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
            i, j = sorted([random.randrange(self._numCities)
                        for _ in range(2)])
            if i < j:
                curCopy = self.inversion(current, i, j)
                break
        return curCopy
    
    def describe(self):
        print()
        print("Number of cities:", self._numCities)
        print("City locations:")
        for i in range(self._numCities):
            print("{0:>12}".format(str(self._locations[i])), end = '')
            if i % 5 == 4:
                print()

    def report(self):
        print()
        print("Best order of visits:")
        self.tenPerRow()
        print("Minimum tour cost: {0:,}".format(round(self._value)))
        print()
        print("Total number of evaluations: {0:,}".format(self._numEval))
                
    def tenPerRow(self):
        for i in range(len(self._solution)):
            print("{0:>5}".format(self._solution[i]), end='')
            if i % 10 == 9:
                print()

