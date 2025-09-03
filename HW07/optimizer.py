from setup import Setup

class HillClimbing(Setup):
    def __init__(self):
        Setup.__init__(self) # Setup 부모 클래스 초기화
        self._pType=0 # 문제 타입 0으로 초기화
        self._limitStuck=100 # limitStuck 100으로 초기화

    def setVariables(self,pType):
        self._pType = pType
        
    # numeric 타입에서만 mutation step size 출력
    def displaySetting(self):
        if self._pType ==1:
            print()
            print("Mutation step size",self._delta)

    def run(self):
        pass


class FirstChoice(HillClimbing):
    def displaySetting(self):
        print()
        print("Search algorithm: First-Choice Hill Climbing")
        super().displaySetting()
        print("Max evaluations with no improvement: {0:,} iterations".format(self._limitStuck))

    # 기존의 firstChoice(p) 대신 run(self,p)로 수정
    def run(self,p):
        current = p.randomInit() 
        valueC = p.evaluate(current)
        i = 0
        # 기존의 LIMIT_STUCK을 self._limitStuck으로 변경
        while i < self._limitStuck:
            successor = p.randomMutant(current)
            valueS = p.evaluate(successor)
            if valueS < valueC:
                current = successor
                valueC = valueS
                i = 0              # Reset stuck counter
            else:
                i += 1
        p.storeResult(current, valueC)

class SteepestAscent(HillClimbing):
    def displaySetting(self):
        print()
        print("Search algorithm: Steepest-Ascent Hill Climbing")
        # 부모 클래스 displaySetting 호출
        HillClimbing.displaySetting(self)

    # 기존의 steepestAscent(p) 대신 run(self,p)로 수정
    def run(self,p):
        current = p.randomInit() 
        valueC = p.evaluate(current)
        while True:
            neighbors = p.mutants(current)
            # 기존의 bestOf 대신 self.bestOf로 메서드 호출
            successor, valueS = self.bestOf(neighbors, p)
            if valueS >= valueC:
                break
            else:
                current = successor
                valueC = valueS
        p.storeResult(current, valueC)

    # 기존의 bestOf(neighbors,p) bestOf(self,neighbors,p)로 수정
    def bestOf(self, neighbors, p): 
        best = neighbors[0]
        bestValue = p.evaluate(best)
        for i in range(1,len(neighbors)):
            newValue = p.evaluate(neighbors[i])
            if(newValue < bestValue):
                best = neighbors[i]
                bestValue = newValue
        return best, bestValue


class GradientDescent(HillClimbing):
    def displaySetting(self):
        print()
        print("Search algorithm: Gradient Descent")
        print()
        # p.getalpha() 대신 Setup의 self._aplha 사용
        print("Udate rate:", self._alpha) 
        # p.getDx() 대신 Setup의 self._dx() 사용
        print("Increment for calculating derivative:", self._dx)

    # 기존의 gradientDescent(p) 대신 run(self,p)로 수정
    def run(self,p):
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

   
        