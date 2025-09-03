from setup import *
import random
import math


class Optimizer(Setup):
    def __init__(self):
        super().__init__()
        self._pType = 0
        self._numExp = 0

    def setVariables(self, parameters):
        super().setVariables(parameters)
        self._pType = parameters['pType']
        self._numExp = parameters['numExp']

    def displayNumExp(self):
        print()
        print("Number of experiments: ", self._numExp)

    # numExp accessor
    def getNumExp(self):
        return self._numExp

    # Setup의 멤버변수 aType accessor
    def getAType(self):
        return self._aType

    # pType이 1일때만, 즉 문제 타입이 numeric인 경우만 mutation step size 출력하는 메서드
    def displaySetting(self):
        if self._pType == 1 and self._aType != 4 and self._aType != 6:
            print()
            print("Mutation step size:", self._delta)

class MetaHeuristics(Optimizer):
    def __init__(self):
        super().__init__()
        self._limitEval = 0
        self._whenBestFound = 0

    def setVariables(self, parameters):
        super().setVariables(parameters)
        self._limitEval = parameters['limitEval']

    def displaySetting(self):
        super().displaySetting()
        print("Number of evaluations until termination: {0:,}".format(self._limitEval))

    def getWhenBestFound(self):
        return self._whenBestFound

    def run(self, p):
        pass


class GA(MetaHeuristics):
    def __init__(self):
        MetaHeuristics.__init__(self)
        self._popSize = 0     # Population size
        self._uXp = 0   # Probability of swappping a locus for Xover
        self._mrF = 0   # Multiplication factor to 1/n for bit-flip mutation
        self._XR = 0    # Crossover rate for permutation code
        self._mR = 0    # Mutation rate for permutation code
        self._pC = 0    # Probability parameter for Xover
        self._pM = 0    # Probability parameter for mutation

    def setVariables(self, parameters):
        MetaHeuristics.setVariables(self, parameters)
        self._popSize = parameters['popSize']
        self._uXp = parameters['uXp']
        self._mrF = parameters['mrF']
        self._XR = parameters['XR']
        self._mR = parameters['mR']

        if self._pType == 1:
            self._pC = self._uXp
            self._pM = self._mrF
        if self._pType == 2:
            self._pC = self._XR
            self._pM = self._mR

    def displaySetting(self):
        print()
        print("Search Algorithm: Genetic Algorithm")
        print()
        MetaHeuristics.displaySetting(self)
        print()
        print("Population size:", self._popSize)
        if self._pType == 1:   # Numerical optimization
            print("Number of bits for binary encoding:", self._resolution)
            print("Swap probability for uniform crossover:", self._uXp)
            print("Multiplication factor to 1/L for bit-flip mutation:",
                  self._mrF)
        elif self._pType == 2: # TSP
            print("Crossover rate:", self._XR)
            print("Mutation rate:", self._mR)
    def run(self, p):
        # Population 생성
        pop = p.initializePop(self._popSize)
        # Population 중 최적해 찾기
        best = self.evalAndFindBest(pop, p)
        numEval = p.getNumEval()
        whenBestFound = numEval
        # limitEval 까지 [다음세대 생성–평가] 반복
        while numEval < self._limitEval:
            newPop = []
            I = 0
            # 다음 세대 생성; start
            while I < self._popSize:
                # 두 개의 parent 뽑기
                par1, par2 = self.selectParents(pop) 
                # numeric(bit 수로 바꿔서 어쩌구), tsp에 따라 방식이 달라짐 
                # 그래서 problem에 구현하여 자손 두 개 생성
                ch1, ch2 = p.crossover(par1, par2, self._pC)
                newPop.extend([ch1, ch2])
                I += 2
            newPop = [p.mutation(ind, self._pM) for ind in newPop]
            pop = newPop
            # 다음 세대 생성; end
            # 다음 세대 값 평가 및 best 업데이트
            newBest = self.evalAndFindBest(pop, p)
            numEval = p.getNumEval()
            if newBest[0] < best[0]:
                best = newBest
                whenBestFound = numEval
        self._whenBestFound = whenBestFound
        bestSolution = p.indToSol(best)
        p.storeResult(bestSolution, best[0])
    
    # 개체 집단에서 최고의 평가값을 가진 개체를 찾는 메서드
    def evalAndFindBest(self, pop, p):
        best = pop[0] # best 값 초기화
        p.evalInd(best) # 평가값 계산
        bestValue = best[0] # bestValue를 best 초기값의 평가값으로 초기화
        # 반복문을 통해 최고의 평가값을 가진 개체 찾기
        for i in range(1,len(pop)):
            p.evalInd(pop[i])
            newValue = pop[i][0]
            if newValue < bestValue:
                best = pop[i]
                bestValue = newValue
        return best

    # 랜덤으로 선택된 두 부모를 반환하는 메서드
    def selectParents(self, pop):
        ind1, ind2 = self.selectTwo(pop)
        par1 = self.binaryTournament(ind1, ind2)
        ind1, ind2 = self.selectTwo(pop)
        par2 = self.binaryTournament(ind1, ind2)
        return par1, par2
    
    # 개체 집단에서 무작위로 두 개체를 선택하는 메서드
    def selectTwo(self, pop):
        popCopy = pop[:]
        random.shuffle(popCopy)
        return popCopy[0], popCopy[1]
    
    # 개체의 평가값을 비교하여 더 좋은 개체를 반환하는 메서드
    def binaryTournament(self, ind1, ind2):
        if ind1[0] < ind2[0]:
            return ind1
        else:
            return ind2

class SimulatedAnnealing(MetaHeuristics):
    def __init__(self):
        super().__init__()
        self._numSample = 100

    def displaySetting(self):
        print()
        print("Search Algorithm: Simulated Annealing")
        super().displaySetting()

    def run(self, p):
        current = p.randomInit()  # 초기 해를 무작위로 선택
        valueC = p.evaluate(current)  # current값 evaluate 
        best = current  # current를 최적의 해로 설정
        bestValue = valueC  # 최적의 해의 평가 값을  valueC로 설정
        whenBestFound = 1  # 최적의 해 찾은 시점 초기화
        temp = self.initTemp(p)  # 초기 temp 설정
        i = 1  # 반복 횟수 초기화

        while True:
            temp = self.tSchedule(temp)  # temp 값 갱신

            # temp가 0이거나 반복 횟수가 지정한 limitEval과 같아지면 반복문 종료
            if temp == 0 or i == self._limitEval:
                break

            neighbor = p.randomMutant(current)  # current의 neghibor 생성
            valueN = p.evaluate(neighbor)  # neghibor값 evaluate
            i += 1
            dE = valueN - valueC
            # 이웃 해가 더 좋은 경우
            if dE < 0:
                current = neighbor  # current를 이웃 해로 설정
                valueC = valueN  # 평가 값을 업데이트
            # 이웃 해가 더 좋지 않은 경우 확률적으로 선택
            elif random.uniform(0, 1) < math.exp(-dE / temp):
                current = neighbor  # 이웃 해를 current로 선택
                valueC = valueN  # 평가 값을 업데이트

            # 최적의 해를 업데이트
            if valueC < bestValue:
                best = current
                bestValue = valueC
                whenBestFound = i  # 최적의 해를 찾은 시점 업데이트

        self._whenBestFound = whenBestFound  
        p.storeResult(best, bestValue)  # 최적의 해와 evaluate값 저장

    # 초기 온도 설정 메서드
    def initTemp(self, p):
        diffs = []
        for i in range(self._numSample):
            c0 = p.randomInit()  
            v0 = p.evaluate(c0)  
            c1 = p.randomMutant(c0)  
            v1 = p.evaluate(c1)  
            diffs.append(abs(v1 - v0)) 
        dE = sum(diffs) / self._numSample  
        t = dE / math.log(2)  
        return t  

     # 온도 감소 메서드
    def tSchedule(self, t):
        return t * (1 - (1 / 10**4))  


class HillClimbing(Optimizer):
    def __init__(self):
        super().__init__()       # init parent class
        self._limitStuck = 0  # Max evaluations with no improvement
        self._numRestart = 0

    def setVariables(self, parameters):
        super().setVariables(parameters)
        self._limitStuck = parameters['limitStuck']
        self._numRestart = parameters['numRestart']

    def displaySetting(self):
        if self._numRestart > 1:
            print()
            print("Number of random restarts: ", self._numRestart)
            # print("Max evaluations with no improvement: {0:,} iterations".format(self._limitStuck))
            # print()
            super().displaySetting()

    def run(self, p):
        pass

    def randomRestart(self, p):
        i = 1
        self.run(p)  # run 메서드 호출
        bestSolution = p.getSolution() 
        bestMinimum = p.getValue()  
        numEval = p.getNumEval()  
        while i < self._numRestart:
            self.run(p)
            newSolution = p.getSolution()  
            newMinimum = p.getValue()  
            numEval += p.getNumEval()  
            if bestMinimum > newMinimum: 
                bestSolution = newSolution
                bestMinimum = newMinimum
            i += 1
        p.storeResult(bestSolution, bestMinimum)  


class Stochastic(HillClimbing):
    def displaySetting(self):
        print()
        print("Search Algorithm: Stochastic Hill Climbing")
        # print()
        # print("Number of random restarts: ",self._numRestart)
        super().displaySetting()
        

    def run(self, p):
        current = p.randomInit()
        valueC = p.evaluate(current)
        i = 0
        while i < self._limitStuck:
            neighbors = p.mutants(current)
            successor, valueS = self.stochasticBest(neighbors, p) # stochasticBest 메서드 호출
            if valueS < valueC:
                current = successor
                valueC = valueS
                i = 0
            else:
                i += 1
        p.storeResult(current, valueC)


    def stochasticBest(self, neighbors, p):
        # Smaller valuse are better in the following list
        valuesForMin = [p.evaluate(indiv) for indiv in neighbors]
        largeValue = max(valuesForMin) + 1
        valuesForMax = [largeValue - val for val in valuesForMin]
        # Now, larger values are better
        total = sum(valuesForMax)
        randValue = random.uniform(0, total)
        s = valuesForMax[0]
        for i in range(len(valuesForMax)):
            if randValue <= s:  # The one with index i is chosen
                break
            else:
                s += valuesForMax[i+1]
        return neighbors[i], valuesForMin[i]


class FirstChoice(HillClimbing):
    def __init__(self):
        super().__init__()

    def displaySetting(self):
        print()
        print("Search Algorithm: First-Choice Hill Climbing")
        # 부모 클래스의 displaySetting 출력
        HillClimbing.displaySetting(self)
        print("Max evaluations with no improvement: {0:,} iterations"
              .format(self._limitStuck))

    def run(self, p):
        current = p.randomInit()
        valueC = p.evaluate(current)
        i = 0
        while i < self._limitStuck:
            successor = p.randomMutant(current)
            valueS = p.evaluate(successor)
            if valueS < valueC:
                current = successor
                valueC = valueS
                i = 0
            else:
                i += 1
        p.storeResult(current, valueC)
  


class SteepestAscent(HillClimbing):
    def __init__(self):
        super().__init__()

    def displaySetting(self):
        print()
        print("Search algorithm: Steepest-Ascent Hill Climbing")
        # 부모 클래스의 displaySetting 출력
        HillClimbing.displaySetting(self)

    def run(self, p):
        current = p.randomInit()
        valueC = p.evaluate(current)
        while True:
            neighbors = p.mutants(current)
            successor, valueS = self.bestOf(neighbors, p)
            if valueS >= valueC:
                break
            else:
                current = successor
                valueC = valueS
        p.storeResult(current, valueC)


    def bestOf(self, neighbors, p):
        best = neighbors[0]
        bestValue = p.evaluate(best)
        for i in range(1, len(neighbors)):
            newValue = p.evaluate(neighbors[i])
            if newValue < bestValue:
                best = neighbors[i]
                bestValue = newValue
        return best, bestValue


class GradientDescent(HillClimbing):
    def displaySetting(self):
        print()
        print("Search Algorithm: Gradient Descent")
        print()
        print("Update rate:", self._alpha)
        print("Increment for calculating derivatives:", self._dx)

    def run(sel, p):
        currentP = p.randomInit() 
        valueC = p.evaluate(currentP)
        while True:
            nextP = p.takeStep(currentP, valueC)
            valueN = p.evaluate(nextP)
            if valueN >= valueC:
                break
            else:
                currentP = nextP
                valueC = valueN
        p.storeResult(currentP, valueC)
