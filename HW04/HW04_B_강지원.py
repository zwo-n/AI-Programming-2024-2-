class Fraction():

    # numerator와 denominator 입력받고 객체를 초기화
    def __init__(self, numerator=0, denominator=1):
        self.numerator = int(numerator)
        self.denominator = int(denominator)

    # numerator 반환
    def getNumerator(self):
        return self.numerator

    # numerator를 입력 받은 value로 설정
    def setNumerator(self, value):
        self.numerator = int(value)

    # denominator 반환
    def getDenominator(self):
        return self.denominator

    # denominator를 입력 받은 value로 설정
    def setDenominator(self, value):
        self.denominator = value

    # 출력 형식에 맞추어 결과 출력
    def print(self):
        print("The fraction is {0}/{1}".format(self.getNumerator(),self.getDenominator()))


class IrreducibleFraction(Fraction):
    # super()를 이용해 부모 객체의 __init__을 불러와 객체 초기화.
    # numerator와 denominator를 각각 gcd로 나눈 값으로 설정.
    def __init__(self, numerator=0, denominator=1):
        super().__init__(numerator, denominator)
        gcd = self._GCD(self.getNumerator(),self.getDenominator())
        self.setNumerator(self.getNumerator() // gcd)
        self.setDenominator(self.getDenominator() // gcd)

    # 유클리드 호제법을 이용해 두 수의 최대공약수 구하기
    def _GCD(self, m, n):
        if(n==0):
            return m
        else:
            return self._GCD(n,m%n)

    # 출력 형식에 맞추어 결과 출력
    def print(self):
        print("The reduced fraction is {0}/{1}".format(self.getNumerator(),self.getDenominator()))

def main():
    numerator = eval(input('Enter the Numerator: '))
    denominator = eval(input('Enter the Denominator: '))
    fraction = Fraction(numerator, denominator)
    fraction.print()
    reduced_fraction = IrreducibleFraction(numerator, denominator)
    reduced_fraction.print()

main()