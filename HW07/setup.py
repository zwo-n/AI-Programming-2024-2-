class Setup:
    # HillClimbing과 Problem에서 사용될 변수 정의
    def __init__(self):
        self._delta = 0.01
        self._alpha = 0.01
        self._dx = 10**(-4)