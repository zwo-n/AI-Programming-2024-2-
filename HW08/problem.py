from setup import *
import random
import math


class Problem(Setup):
    def __init__(self):
        super().__init__()
        self._solution = []
        self._value = 0
        self._numEval = 0
        self._results = ()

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
        self._results = results

    # 매개 변수로 parameters 추가
    def setVariables(self, parameters):
        super().setVariables(parameters)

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

    # self._results를 이용해 결과 출력
    def report(self):
        print()
        print("Average objective value: {0:,}".format(self._results[2]))
        print("Average number of evaluations: {0:,}".format(self._results[3]))
        print()
        print("Best Solution found:")
        print(self.coordinate())  # Convert list to tuple
        print("Best value: {0:,.3f}".format(self._results[1]))
        super().report()

    def coordinate(self):
        c = [round(value, 3) for value in self._solution]
        return tuple(c)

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

    # self._results를 이용해 결과 출력
    def report(self):
        print()
        print("Average tour cost: {0:,.3f}".format(self._results[2]))
        print("Average number of evaluations: {0:,}".format(self._results[3]))
        print()
        print("Best tour found:")
        self.tenPerRow()  # Convert list to tuple
        print("Best tour cost: {0:,.3f}".format(self._results[1]))
        super().report()

    def tenPerRow(self):
        for i in range(len(self._solution)):
            print("{0:>5}".format(self._solution[i]), end='')
            if i % 10 == 9:
                print()
