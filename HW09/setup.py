# 각 설정값들을 초기화하고 설정하는 최상위 클래스
class Setup:
    def __init__(self):
        self._aType = 0
        self._delta = 0     # Step size for axis-parallel mutation
        self._alpha = 0     # Update rate for gradient descent
        self._dx = 0        # Increment for calculating derivative
        self._resolution =0

    def setVariables(self, parameters):
        self._aType = parameters['aType']
        self._delta = parameters['delta']
        self._alpha = parameters['alpha']
        self._dx = parameters['dx']
        self._resolution = parameters['resolution']
        
    def getAType(self):
        return self._aType
