from setup import *
import random
import math


class Optimizer(Setup):
    def __init__(self):
        super().__init__()
        self._pType = 0
        self._numExp = 0

    # setUp클래스의 메서드 호출 및 멤버 변수 설정
    def setVariables(self, parameters):
        super().setVariables(parameters)
        self._pType = parameters['pType']
        self._numExp = parameters['numExp']

    # numExp 출력 메서드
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
        if self._pType == 1:
            print()
            print("Mutation step size:", self._delta)

# SimulatedAnnealing 클래스의 부모클래스
# 클래스 변수 초기화와 메서드 오버라이드
class MetaHeuristics(Optimizer):
    def __init__(self):
        super().__init__()
        self._limitEval = 0
        self._whenBestFound = 0
        self._numSample = 10

    def setVariables(self, parameters):
        super().setVariables(parameters)
        self._limitEval = parameters['limitEval']

    def displaySetting(self):
        super().displaySetting()

    def getWhenBestFound(self):
        return self._whenBestFound

    def run(self, p):
        pass


class SimulatedAnnealing(MetaHeuristics):
    def __init__(self):
        super().__init__()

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

        f = open('anneal.txt', 'w')  # 결과 저장 파일 열기
        i = 1  # 반복 횟수 초기화
        while True:
            f.write(str(valueC) + '\n')  # valueC을 파일에 기록
            temp = self.tSchedule(temp)  # temp 값 갱신

            # temp가 0이거나 반복 횟수가 지정한 limitEval과 같아지면 반복문 종료
            if temp == 0 or i == self._limitEval:
                break

            neighbor = p.randomMutant(current)  # current의 neghibor 생성
            valueN = p.evaluate(neighbor)  # neghibor값 evaluate

            # 이웃 해가 더 좋은 경우
            if (valueN - valueC) < 0:
                current = neighbor  # current를 이웃 해로 설정
                valueC = valueN  # 평가 값을 업데이트
            # 이웃 해가 더 좋지 않은 경우 확률적으로 선택
            elif random.uniform(0, 1) < math.exp(-1 * (valueN - valueC) / temp):
                current = neighbor  # 이웃 해를 current로 선택
                valueC = valueN  # 평가 값을 업데이트

            # 최적의 해를 업데이트
            if valueC < bestValue:
                best = current
                bestValue = valueC
                whenBestFound = i  # 최적의 해를 찾은 시점 업데이트
            i += 1  # 반복 횟수 증가

        self._whenBestFound = whenBestFound  
        p.storeResult(best, bestValue)  # 최적의 해와 evaluate값 저장
        f.close()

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
        print("Max evaluations with no improvement: {0:,} iterations".format(self._limitStuck))
        print()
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
        print()
        print("Number of random restarts: ",self._numRestart)
        super().displaySetting()
        

    def run(self, p):
        current = p.randomInit()
        valueC = p.evaluate(current)
        f = open('stochastic.txt', 'w')  # 결과 저장 파일 열기
        i = 0
        while i < self._limitStuck:
            neighbors = p.mutants(current)
            successor, valueS = self.stochasticBest(neighbors, p) # stochasticBest 메서드 호출
            f.write(str(valueC) + '\n') 
            if valueS < valueC:
                current = successor
                valueC = valueS
                i = 0
            else:
                i += 1
        p.storeResult(current, valueC)
        f.close()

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
        f = open('first.txt', 'w')  # 결과를 저장할 파일 열기
        i = 0
        while i < self._limitStuck:
            successor = p.randomMutant(current)
            valueS = p.evaluate(successor)
            f.write(str(valueC) + '\n')  # 파일 기록
            if valueS < valueC:
                current = successor
                valueC = valueS
                i = 0
            else:
                i += 1
        p.storeResult(current, valueC)
        f.close()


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
        f = open('steepest.txt', 'w')  # 결과를 저장할 파일 열기
        while True:
            neighbors = p.mutants(current)
            successor, valueS = self.bestOf(neighbors, p)
            f.write(str(valueC) + '\n')  # 파일 기록
            if valueS >= valueC:
                break
            else:
                current = successor
                valueC = valueS
        p.storeResult(current, valueC)
        f.close()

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
        f = open("gradient.txt", "w")  # 결과를 저장할 파일 열기
        while True:
            nextP = p.takeStep(currentP, valueC)
            valueN = p.evaluate(nextP)
            f.write(str(valueC) + '\n')  # 파일 기록
            if valueN >= valueC:
                break
            else:
                currentP = nextP
                valueC = valueN
        p.storeResult(currentP, valueC)
        f.close()
