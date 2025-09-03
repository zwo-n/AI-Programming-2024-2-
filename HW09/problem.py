from setup import *
import random
import math


class Problem(Setup):
    def __init__(self):
        super().__init__()
        self._solution = []
        self._value = 0
        self._numEval = 0
        
        # 새로운 멤버 변수 추가
        self._pFileName = ''
        self._bestSolution = 0
        self._bestMinimum = 0
        self._avgMinimum = 0
        self._avgNumEval = 0
        self._sumOfNumEval = 0
        self._avgWhen = 0

    # 멤버 변수 solution accessor
    def getSolution(self):
        return self._solution

    # 멤버 변수 value accessor
    def getValue(self):
        return self._value

    # 멤버 변수 numEval accessor
    def getNumEval(self):
        return self._numEval

    # 결과 저장 메서드
    # results = (bestSolution, bestMinimum, avgMinimum,avgNumEval, sumOfNumEval, avgWhen)
    def storeExpResult(self, results):
        self._bestSolution = results[0]
        self._bestMinimum = results[1]
        self._avgMinimum = results[2]
        self._avgNumEval = results[3]
        self._sumOfNumEval = results[4]
        self._avgWhen = results[5]

    # 매개 변수로 parameters 추가
    def setVariables(self, parameters):
        super().setVariables(parameters)
        self._pFileName = parameters['pFileName']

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
        if (self._avgWhen != 0):
            print("Average iteration of finding the best solution: {0:,}".format(self._avgWhen))
        print()
        print("Total number of evaluations: {0:,}".format(self._numEval))

    

class Numeric(Problem):
    def __init__(self):
        Problem.__init__(self)
        self._expression = ''
        self._domain = []   # domain as a list

    # Numeric methods

    # 매개 변수로 parameters 추가
    def setVariables(self, parameters):
        super().setVariables(parameters)
        # parameters를 통해 문제 파일 명 전달
        infile = open(parameters['pFileName'], 'r')
        self._expression = infile.readline()
        varNames = []
        low = []
        up = []
        line = infile.readline()
        while line != "":
            data = line.split(',')
            varNames.append(data[0])
            low.append(float(data[1]))
            up.append(float(data[2]))
            line = infile.readline()
        infile.close()
        self._domain = [varNames, low, up]

    def getDelta(self):
        return self._delta

    def randomInit(self):
        low, up = self._domain[1], self._domain[2]
        init = []
        for i in range(len(low)):
            r = random.uniform(low[i], up[i])
            init.append(r)
        return init

    def evaluate(self, current):
        self._numEval += 1
        expr = self._expression
        varNames = self._domain[0]
        for i in range(len(varNames)):
            assignment = varNames[i] + '=' + str(current[i])
            exec(assignment)
        return eval(expr)

    def mutants(self, current):
        neighbors = []
        for i in range(len(current)):
            mutant = self.mutate(current, i, self.getDelta())
            neighbors.append(mutant)
            mutant = self.mutate(current, i, -self.getDelta())
            neighbors.append(mutant)
        return neighbors

    def mutate(self, current, i, d):
        curCopy = current[:]
        l = self._domain[1][i]
        u = self._domain[2][i]
        if l <= (curCopy[i] + d) <= u:
            curCopy[i] += d
        return curCopy

    def randomMutant(self, current):
        i = random.randint(0, len(current) - 1)
        if random.uniform(0, 1) > 0.5:
            d = self.getDelta()
        else:
            d = -self.getDelta()
        return self.mutate(current, i, d)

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
        print("Average objective value: {0:,}".format(self._avgMinimum))
        print("Average number of evaluations: {0:,}".format(self._avgNumEval))
        print()
        print("Best Solution found:")
        print(self.coordinate())  # Convert list to tuple
        print("Best value: {0:,.3f}".format(self._bestMinimum))
        super().report()

    def coordinate(self):
        c = [round(value, 3) for value in self._solution]
        return tuple(c)
    # 1. make gradient at point 'x' (grad) through "gradient" method
    # 2. make copy of 'x' (xCopy)
    # 3. update xCopy using for statement. (xCopy = xCopy - alpha * grad)
    # 4. Check if 'xCopy' is within the domain through "isLegal" method
    # 5. If True, retun xCopy, otherwise, return x
    # 연습해보기
    def takeStep(self, x, v):
        grad = self.gradient(x, v)
        xCopy = x[:]
        for i in range(len(xCopy)):
            xCopy[i] = xCopy[i] - self._alpha * grad[i]
        if self.isLegal(xCopy):
            return xCopy
        else:
            return x

    def gradient(self, x, v):
        grad = []
        for i in range(len(x)):
            xCopy = x[:]
            xCopy[i] += self._dx
            g = (self.evaluate(xCopy) - v) / self._dx
            grad.append(g)
        return grad

    def isLegal(self, x):
        low = self._domain[1]
        up = self._domain[2]
        legal = True
        for i in range(len(x)):
            if x[i] < low[i] or up[i] < x[i]:
                legal = False
                break
        return legal

    def getAlpha(self):
        return self._alpha

    def getDx(self):
        return self._dx
    
    # 객체 초기화 메서드
    def initializePop(self,size):
        pop =[]
        for i in range(size):
            chromosome = self.randBinStr()
            pop.append([0, chromosome])
        return pop
    
    # 교차 연산을 수행해 두 개체의 교차된 후손을 반환하는 메서드
    def crossover(self, ind1, ind2, uXp):
        chr1, chr2 = self.uXover(ind1[1], ind2[1], uXp)
        return [0, chr1], [0, chr2]

    # 확률 uXp에 따라 두 염색체 chr1, chr2를 교차하여 반환하는 메서드
    def uXover(self, chrInd1, chrInd2, uXp):
        # chrInd1, chrInd2의 각 원소를 확률적(uXp)으로 crossover
        chr1 = chrInd1[:] # Make copies
        chr2 = chrInd2[:]
        # implement
        for i in range(len(chr1)):
            if random.uniform(0,1) < uXp:
                chr1[i], chr2[i] = chr2[i], chr1[i]
        return chr1, chr2
    
    # 확률에 따라 돌연변이 적용 후 새로운 개체를 반환하는 메서드
    def mutation(self, ind, mrF):
        child = ind[:]
        n = len(ind[1])
        for i in range(n):
            if random.uniform(0,1) < mrF * (1/n):
                child[1][i] = 1 - child[1][i]
        return child
    
    # 이전 문자열을 랜덤한 값으로 이루어진 염색체 생성 메서드
    def randBinStr(self):
        # Numeric 문제의 변수 N (self._domain[0]) 개에 대해서,
        # 각 변수 별 self._resolution 크기의 random binary 생성
        # N=5, self._resolution=10 이라면,
        # 50길이의 [1, 0, 1, 0, 0, 1, 0, 1, …] 배열 생성하여 반환
        k = len(self._domain[0]) * self._resolution # 내가 resolution 임의로 만든 것임
        chromosome = []
        for i in range(k):
            allele = random.randint(0,1)
            chromosome.append(allele)
        return chromosome

    # 이진코드를 십진수로 변환하는 메서드
    def binaryToDecimal(self,binCode,l,u):
        r = len(binCode)
        decimalValue =0
        for i in range(r):
            decimalValue += binCode[i] *(2 **(r-1-i))
        return l +(u-l) * decimalValue / 2**r

    # 평가 수행 메서드
    def evalInd(self, ind):
        ind[0] = self.evaluate(self.decode(ind[1]))

    # 이진 문자열인 chromosome을 해독 후,
    # 각 변수를 해당하는 십진수 값으로 변환
    def decode(self, chromosome):
        r = self._resolution
        low = self._domain[1]
        up = self._domain[2]
        genotype = chromosome[:]
        phenotype = []
        start = 0
        end = r
        for var in range(len(self._domain[0])):
            value = self.binaryToDecimal(genotype[start:end],low[var],up[var])
            phenotype.append(value)
            start +=r
            end += r
        return phenotype
    
    # 해석된 값들로 이루어진 리스트를 반환
    def indToSol(self, ind):
        return self.decode(ind[1])

class Tsp(Problem):
    def __init__(self):
        Problem.__init__(self)
        self._numCities = 0
        self._locations = []       # A list of tuples
        self._distanceTable = []

    # Tsp methods

    def setVariables(self, parameters):
        super().setVariables(parameters)
        # parameters를 통해 문제 파일 명 전달
        infile = open(parameters['pFileName'], 'r')
        self._numCities = int(infile.readline())
        line = infile.readline()
        while line != '':
            self._locations.append(eval(line))
            line = infile.readline()
        infile.close()
        self._distanceTable = self.calcDistanceTable()

    def calcDistanceTable(self):
        table = []
        for i in range(self._numCities):
            row = []
            for j in range(self._numCities):
                dx = self._locations[i][0] - self._locations[j][0]
                dy = self._locations[i][1] - self._locations[j][1]
                d = round(math.sqrt(dx**2 + dy**2), 1)
                row.append(d)
            table.append(row)
        return table

    def randomInit(self):
        init = list(range(self._numCities))
        random.shuffle(init)
        return init

    def evaluate(self, current):
        self._numEval += 1
        n = self._numCities
        table = self._distanceTable
        cost = 0
        for i in range(n - 1):
            locFrom = current[i]
            locTo = current[i+1]
            cost += table[locFrom][locTo]
        cost += table[current[n-1]][current[0]]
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

    def inversion(self, current, i, j):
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
            print("{0:>12}".format(str(self._locations[i])), end='')
            if i % 5 == 4:
                print()

    def report(self):
        print()
        print("Average objective value: {0:,}".format(self._avgMinimum))
        print("Average number of evaluations: {0:,}".format(self._avgNumEval))
        print()
        print("Best Solution found:")
        self.tenPerRow()  # Convert list to tuple
        print("Best value: {0:,.3f}".format(self._bestMinimum))
        super().report()

    def tenPerRow(self):
        for i in range(len(self._solution)):
            print("{0:>5}".format(self._solution[i]), end='')
            if i % 10 == 9:
                print()

    # 개체 초기화 메서드
    def initializePop(self,size):
        # n = self._numCities
        pop =[]
        for i in range(size):
            chromosome = self.randomInit()
            pop.append([0, chromosome])
        return pop
    
    # 개체 평가 수행 메서드
    def evalInd(self, ind):
        ind[0] = self.evaluate(ind[1])

    # 교차 연산을 수행 후, 두 개체의 교차된 후손 반환하는 메서드
    # 난수가 교차율보다 작거나 같으면 교차
    def crossover(self, ind1, ind2, XR):
        if random.uniform(0, 1) <= XR: 
            chr1, chr2 = self.oXover(ind1[1], ind2[1])
        else:
            chr1, chr2 = ind1[1][:], ind2[1][:]
        return [0, chr1], [0, chr2]
    
    # 확률에 따라 돌연변이 적용 후 새로운 개체 반환
    def mutation(self, ind, mR):
        # mR 확률로 inversion 수행
        # ind 길이 사이의 수 두 i,j (where i < j) 선정
        # self.inversion 메소드 활용하여 inversion
        child = ind[:] 
        if random.uniform(0,1) <= mR:
            i,j = sorted([random.randrange(self._numCities) for _ in range(2)])
            child[1] = self.inversion(child[1],i,j)
        return child

    # 해석된 값 리스트 반환 메서드
    def indToSol(self, ind):
        return ind[1]
    
    # ordered crossover 수행 후 교차된 후손 반환하는 메서드
    def oXover(self, chrInd1, chrInd2):
        chr1 = chrInd1[:]
        chr2 = chrInd2[:]
        size = len(chr1)
        # 작은 값부터 정렬
        a,b = sorted([random.randrange(size) for _ in range(2)])

        # 리스트 초기화
        holes1, holes2 = [True] * size, [True]* size 

        # 교차할 부분의 인덱스 값 False로 변경
        for i in range(size):
            if i< a or i > b:
                holes1[chr2[i]] = False
                holes2[chr1[i]] = False
        
        temp1, temp2 = chr1, chr2

        k1, k2 = b+1, b+1
        
        # 유전자 교환 및 새로운 chr1, chr2 생성
        for i in range(size):
            if not holes1[temp1[(i+b+1)% size]]:
                chr1[k1 % size] = temp1[((i+b+1)% size)]
                k1 += 1
            if not holes2[temp2[(i+b+1)% size]]:
                chr2[k2 % size] = temp2[((i+b+1)% size)]
                k2 += 1

        # a부터 b까지의 chr1, chr2를 서로 교환
        for i in range(a,b+1):
            chr1[i], chr2[i] = chr2[i], chr1[i]
        
        return chr1, chr2