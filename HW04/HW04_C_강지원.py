import random
class Contestant:
    # name과 score 값을 받아 객체를 초기화
    def __init__(self, name="", score=0):
        self.name = name
        self.score = score
    
    # name 반환
    def getName(self):
        return self.name
    
    # score 반환
    def getScore(self):
        return self.score
    
    # score를 입력 받은 value로 설정
    def setScore(self,value):
        self.score = value
    
    # name을 입력 받은 value로 설정
    def setName(self,value):
        self.name = value
    

class Human(Contestant):
    # "rock", "scissors", "paper"를 요소로 하는 contents 리스트 선언
    # choice가 contents에 있는 요소들 중 하나의 값이어야 제대로 된 입력.
    # 제대로 된 입력이 되지 않았다면, "invalid choice"를 출력하고 올바른 값이 입력될 때까지 반복.
    def makeChoice(self):
        contents= ["rock","scissors","paper"]
        while True:
            choice = input("\n{0}, enter your choice: ".format(self.getName()))
            if choice in contents:
                return choice
            else:
                print("invalid choice {}".format(choice))


# "rock", "scissors", "paper"를 요소로 하는 contents 리스트 선언
# random.choice()를 이용해 contents 요소 중 하나를 랜덤하게 선택되도록 함.
class Computer(Contestant):
    def makeChoice(self):
        contents= ["rock","scissors","paper"]
        choice = random.choice(contents)
        print("{0} chooses {1}".format(self.getName(), choice))
        return choice
        

def playGame(h, c):
    choiceH = h.makeChoice()
    choiceC = c.makeChoice()
    if choiceH == choiceC:
        pass
    elif judge(choiceH, choiceC):
        h.setScore(h.getScore() + 1)
    else:
        c.setScore(c.getScore() + 1)

def judge(choiceH, choiceC):
    if ((choiceH == 'rock' and choiceC == 'scissors') 
        or(choiceH == 'paper' and choiceC == 'rock') 
        or(choiceH == 'scissors' and choiceC == 'paper')):
        return True
    else:
        return False

def main():
    # Human 객체와 Computer 객체 각각 생성
    human = Human()
    computer = Computer()

    # 부모 클래스의 메서드(= setName)을 이용해 입력 받은 값으로 name 설정
    human.setName(input("Enter name of human: "))
    computer.setName(input("Enter name of computer: "))

    # 게임을 세 번 반복 진행하며, 한 번 진행할 때마다 스코어를 출력
    for _ in range(3):
        playGame(human,computer)
        print("{0}: {1}, {2},: {3}".format(human.getName(),human.getScore(),computer.getName(),computer.getScore()))

    # 부모 클래스의 메서드(getScore)를 이용해 점수 불러오기
    # 점수 비교를 통해 게임 결과 반환
    h_score = human.getScore()
    c_score = computer.getScore()
    if (h_score > c_score):
        print("\n{} WIN".format(human.getName().upper()))
    elif (h_score < c_score):
        print("\n{} WIN".format(computer.getName().upper()))
    else:
        print("\nTIE")

main()