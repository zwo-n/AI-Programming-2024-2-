import numpy as np

def main():
    ml = ML()
    fileName = input("Enter the file name of training data: ")
    ml.setData('train', fileName)
    fileName = input("Enter the file name of test data: ")
    ml.setData('test', fileName)
    ml.buildModel()
    ml.testModel()
    ml.report()

class ML:
    def __init__(self):
        self._trainDX = np.array([]) # Feature value matrix (training data)
        self._trainDy = np.array([]) # Target column (training data)
        self._testDX = np.array([])  # Feature value matrix (test data)
        self._testDy = np.array([])  # Target column (test data)
        self._testPy = np.array([])  # Predicted values for test data
        self._rmse= 0          # Root mean squared error
        self._aType = 0        # Type of learning algoritm
        self._w = np.array([]) # Optimal weights for linear regression
        self._k = 0            # k value for k-NN

    def setData(self, dtype, fileName): # set class variables
        XArray, yArray = self.createMatrices(fileName)
        if dtype == 'train':
            self._trainDX = XArray
            self._trainDy = yArray
        elif dtype == 'test':
            self._testDX = XArray
            self._testDy = yArray
            self._testPy = np.zeros(np.size(yArray)) # Initialize to all 0
            
    def createMatrices(self, fileName): # Read data from file and make arrays
        infile = open(fileName, 'r')
        XSet = []
        ySet = []
        for line in infile:
            data = [float(x) for x in line.split(',')]
            features = data[0:-1]
            target = data[-1]
            XSet.append(features)
            ySet.append(target)
        infile.close()
        XArray = np.array(XSet)
        yArray = np.array(ySet)
        return XArray, yArray

    def buildModel(self):
        print()
        print("Which learning algorithm do you want to use?")
        print(" 1. Linear Regression")
        print(" 2. k-NN")
        aType = int(input("Enter the number: "))
        self._aType = aType
        if aType == 1:
            self._w = self.linearRegression()
        elif aType == 2:
            self._k = int(input("Enter the value for k: "))

    def linearRegression(self): # Do linear regression and return optimal w
        X = self._trainDX
        n = np.size(self._trainDy)
        X0 = np.ones([n, 1])
        nX = np.hstack((X0, X)) # Add a column of all 1's as the first column
        y = self._trainDy
        t_nX = np.transpose(nX)
        return np.dot(np.dot(np.linalg.inv(np.dot(t_nX, nX)), t_nX), y)

    def testModel(self):
        n = np.size(self._testDy)
        if self._aType == 1:
            self.testLR(n)
        elif self._aType == 2:
            self.testKNN(n)

    def testLR(self, n): # Test linear regression with the test set
        for i in range(n):
            self._testPy[i] = self.LR(self._testDX[i])
 
    def LR(self, data): # Apply linear regression to a test data
        nData = np.insert(data, 0, 1)
        return np.inner(self._w, nData)
        
    def testKNN(self, n): # Apply k-NN to the test set
        for i in range(n):
            self._testPy[i] = self.kNN(self._testDX[i])

    ### Implement the following and other necessary methods
    def kNN(self, query):
        closestK = self.findCK(query)
        predict = self.takeAvg(closestK)
        return predict
    
    def findCK(self, query):
        m = np.size(self._trainDy) # Number of training data
        k = self._k
        closestK = np.arange(2 * k).reshape(k, 2) # Prepare a k x 2 matrix
        for i in range(k):
            closestK[i, 0] = i
            closestK[i, 1] = self.sDistance(self._trainDX[i], query)
        for i in range(k, m):
            self.updateCK(closestK, i, query)
        return closestK

    def sDistance(self, dataA, dataB): # Return the squared distance
        dim = np.size(dataA) # data dimension
        sumOfSquares = 0
        for i in range(dim):
            sumOfSquares += (dataA[i] - dataB[i]) ** 2
        return sumOfSquares
    
    def updateCK(self, closestK, i, query): # i replaces the worst if better
        d = self.sDistance(self._trainDX[i], query)
        j = np.argmax(closestK[:, 1])
        if closestK[j, 1] > d:
            closestK[j, 0] = i
            closestK[j, 1] = d

    def takeAvg(self, closestK):
        k = self._k
        total = 0
        for i in range(k):
            j = closestK[i, 0]
            total += self._trainDy[j]
        return total / k
    
    def report(self):
        self.calcRMSE()
        print()
        print("RMSE: ", round(self._rmse, 2))

    def calcRMSE(self):
        n = np.size(self._testDy) # Number of test data
        totalSe = 0
        for i in range(n):
            se = (self._testDy[i] - self._testPy[i]) ** 2
            totalSe += se
        self._rmse = np.sqrt(totalSe) / n


main()
#####
# -- linear Regression --
#  회귀 분석의 가장 기본적이고 널리 사용되는 기법
#  주어진 데이터에서 독립 변수(Feature)와 종속 변수(Target) 간의 관계를 모델링하는 방법
# 선형 회귀는 간단하지만 강력한 모델, 특히 변수들 간의 관계가 선형일 때 매우 효과적 
# 그러나 비선형 관계나 복잡한 데이터에 대해서는 다른 모델이 필요할 수 있음

# -- knn모델 --
# K 값 선택은 데이터셋과 문제에 따라 다르기 때문에, 
# 다양한 K 값으로 실험을 통해 최적의 값을 찾는 것이 중요합니다.

# 작은 K (1,3,5 등) : 민감하고 과적합을 유발할 수 있음
# 작은 수로 할때는 홀수를 권장 / 짝수이면 똑같은 결과 발생시 양쪽에 같은 표를 부과하므로

# 큰 K (15,20,30 등): 더 일반화된 모델을 만들어 과소적합을 방지할 수 있지만, 
# 너무 커지면 성능이 떨어질 수 있습니다.

# 교차 검증을 통해 K 값을 최적화하는 방법을 권장합니다.

##
# -- RMSE --
#  RMSE는 오류의 크기를 제곱하여 평균을 낸 후 제곱근을 취한 값입니다. 
#  이는 오차의 평균 크기를 나타내며, 값이 작을수록 모델의 성능이 더 좋다는 의미입니다.

